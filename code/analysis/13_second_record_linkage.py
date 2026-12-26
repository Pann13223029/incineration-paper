#!/usr/bin/env python3
"""Link the annual records a second time with a different method.

The main linkage (identity_utils.py) adds up points under fixed rules. This
stage links the same records with match probabilities (Fellegi & Sunter, 1969):
the weight of each field is estimated from the data by expectation maximization,
and the best one-to-one set of links is chosen for each prefecture and pair of
years. A second pass bridges gaps of missing years. The method, its fields, and
its thresholds were fixed before any link or coverage result was seen.

Fields: municipality code and name, facility name, start year, processing
capacity, furnace count, furnace type, method, facility type, throughput, and
the official code within one code period. Not used: generator capacity,
generation, heat use (they are outcomes), and the facility-change field.

A rebuilt plant counts as a new facility: a later record whose start year falls
in or after the earlier record's year is linked only if the processing capacity
and furnace count are unchanged.

This is a sensitivity check of the coverage split, not an independent validation
of any link. It replaces no lineage used elsewhere.

Outputs: output/second_linkage_split.csv, output/second_linkage_gains.csv and
output/second_linkage_check.md.
"""

from __future__ import annotations

import importlib.util
import re
import unicodedata
import warnings
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

from identity_utils import _record_fingerprint
from panel_utils import OUTPUT_DIR, load_panel, write_stage_manifest

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
PROCESSED = REPO_ROOT / "data" / "processed"
SPLIT_CSV = Path(OUTPUT_DIR) / "second_linkage_split.csv"
GAINS_CSV = Path(OUTPUT_DIR) / "second_linkage_gains.csv"
REPORT_MD = Path(OUTPUT_DIR) / "second_linkage_check.md"

YEARS = range(2005, 2025)
FIELDS = ["name", "municipality", "start_year", "capacity", "furnaces", "furnace_type", "method", "facility_type", "throughput", "code"]
LEVELS = [5, 3, 4, 4, 2, 2, 2, 2, 4, 2]  # agreement levels per field, 0 = agrees
START_M = [[0.85, 0.08, 0.04, 0.02, 0.01], [0.95, 0.03, 0.02], [0.95, 0.03, 0.015, 0.005], [0.93, 0.03, 0.02, 0.02],
           [0.97, 0.03], [0.97, 0.03], [0.97, 0.03], [0.97, 0.03], [0.4, 0.35, 0.2, 0.05], [0.97, 0.03]]
NUMERALS = {"一": "1", "二": "2", "三": "3", "四": "4", "五": "5"}
VARIANTS = [("ゴミ", "ごみ"), ("塵芥", "ごみ"), ("じん芥", "ごみ"), ("じんかい", "ごみ"), ("塵かい", "ごみ"), ("ヶ", "ケ"), ("ヵ", "ケ"),
            ("が丘", "ケ丘"), ("澤", "沢"), ("龍", "竜"), ("廣", "広"), ("櫻", "桜"), ("國", "国"), ("渡邊", "渡辺"), ("嶋", "島"), ("冨", "富")]
logit = lambda p: float(np.log(p / (1 - p)))  # noqa: E731
VERSIONS = {  # rule set, minimum log odds
    "Main version (probability 0.90 or more)": ("base", logit(0.90)),
    "Stricter (0.999 or more, no change in start year or capacity)": ("strict", logit(0.999)),
    "Looser (0.50 or more, rebuilt plants may continue)": ("loose", logit(0.50)),
}


# ------------------------------------------------------------------ the records
def read_records() -> pd.DataFrame:
    """The unique panel records, with the municipality name added from the workbooks."""
    spec = importlib.util.spec_from_file_location("parse_stage", SCRIPT_DIR / "02_parse_facility_panel.py")
    parser = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(parser)
    parser.COLUMN_DEFS = [*parser.COLUMN_DEFS, ("municipality_name", ["地方公共団体名"])]
    parser.STANDARDIZED_FIELDS = (*parser.STANDARDIZED_FIELDS, "municipality_name")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        raw = pd.concat([parser.parse_year(year) for year in YEARS], ignore_index=True)
    source = pd.read_csv(
        PROCESSED / "incineration_panel.csv", low_memory=False, dtype={"facility_code": "string", "muni_code": "string"}
    )
    if len(raw) != len(source) or not raw["fiscal_year"].eq(source["fiscal_year"]).all():
        raise ValueError("The workbooks and incineration_panel.csv are not in the same row order")
    columns = list(source.columns)
    raw["source_record_id"] = source.apply(lambda row: "record_" + _record_fingerprint(row, columns)[:20], axis=1)
    raw = raw.drop_duplicates("source_record_id")
    panel = load_panel()[["source_record_id", "stable_site_id"]]
    records = raw.merge(panel, on="source_record_id", how="inner", validate="one_to_one")
    if len(records) != len(panel):
        raise ValueError("Some panel records have no row in the raw workbooks")
    # One facility-year listed under two municipality codes counts once.
    same = ["fiscal_year", "facility_name", "throughput_t_year", "capacity_t_day", "year_started", "power_capacity_kw", "power_generated_mwh", "n_furnaces"]
    repeated = records.duplicated([*same, "municipality_name"], keep="last") & records["facility_name"].notna()
    return records[~repeated].reset_index(drop=True)


def clean(value) -> str:
    if not isinstance(value, str):
        return ""
    text = unicodedata.normalize("NFKC", value).lower()
    for old, new in VARIANTS:
        text = text.replace(old, new)
    text = re.sub(r"第([一二三四五])", lambda match: "第" + NUMERALS[match.group(1)], text)
    text = re.sub(r"([一二三四五])(?=号)", lambda match: NUMERALS[match.group(1)], text)
    text = re.sub(r"[\s、。,.・·()\[\]「」『』<>【】/~〜:;*_\-‐‑–—―−]", "", text)
    return text.replace("ー", "")


def describe(records: pd.DataFrame) -> list[dict]:
    """Cleaned comparison fields of each record."""
    rows = []
    for row in records.itertuples():
        municipality, name = clean(row.municipality_name), clean(row.facility_name)
        body = re.sub(r"(一部事務組合|広域行政事務組合|広域連合|事務組合|組合|清掃管理事務所)$", "", municipality)
        place = re.sub(r"(市|町|村)$", "", municipality)
        short = name
        for part in sorted({municipality, body, clean(row.prefecture)}, key=len, reverse=True):
            if len(part) >= 2:
                short = short.replace(part, "")
        if len(place) >= 2 and short.startswith(place):
            short = short[len(place):]
        short = short if len(short) >= 2 else name
        start = row.year_started if 1950 <= (row.year_started or 0) <= 2035 else np.nan
        rows.append({
            "year": row.fiscal_year, "municipality_code": "" if pd.isna(row.muni_code) else str(row.muni_code).split(".")[0].zfill(5),
            "municipality": municipality, "body": body, "place": place, "name": name, "short": short,
            "numbers": frozenset(re.findall(r"\d+", short)), "directions": frozenset(re.findall(r"[東西南北]", short)),
            "start": start, "capacity": row.capacity_t_day if row.capacity_t_day > 0 else np.nan,
            "furnaces": row.n_furnaces if row.n_furnaces > 0 else np.nan, "furnace_type": clean(row.operation_mode),
            "method": clean(row.furnace_type), "facility_type": clean(row.facility_type), "throughput": row.throughput_t_year,
            "code": "" if pd.isna(row.facility_code) else str(row.facility_code).strip(),
        })
    return rows


# ------------------------------------------------------------------ comparison
@lru_cache(maxsize=None)
def similarity(left: str, right: str) -> float:
    if left == right:
        return 1.0
    a, b = (Counter(text[i:i + 2] for i in range(len(text) - 1)) if len(text) > 1 else Counter([text]) for text in (left, right))
    return 2 * sum((a & b).values()) / max(1, sum(a.values()) + sum(b.values()))


def log_gap(left: float, right: float, limits: tuple[float, ...]) -> int:
    if not (left > 0 and right > 0):
        return -1
    gap = abs(np.log(left / right))
    return next((level for level, limit in enumerate(limits) if gap <= limit), len(limits))


def compare(a: dict, b: dict) -> tuple[int, ...]:
    """Agreement level of each field for an earlier record a and a later record b; -1 = missing."""
    if not a["name"] or not b["name"]:
        name = -1
    else:
        score = max(similarity(a["short"], b["short"]), similarity(a["name"], b["name"]))
        conflict = any(a[key] and b[key] and not a[key] & b[key] for key in ("numbers", "directions"))
        name = 0 if score == 1 else 4 if conflict else 1 if score >= 0.7 else 2 if score >= 0.4 else 3
    if (a["municipality_code"] and a["municipality_code"] == b["municipality_code"]) or a["municipality"] == b["municipality"]:
        municipality = 0
    elif (
        any(x["body"] and (x["body"] in y["municipality"] or x["body"] in y["name"]) for x, y in ((a, b), (b, a)))
        or similarity(a["body"], b["body"]) >= 0.5
        or any(len(x["place"]) > 1 and x["place"] in y["name"] for x, y in ((a, b), (b, a)))
    ):
        municipality = 1
    else:
        municipality = 2
    if np.isnan(a["start"]) or np.isnan(b["start"]):
        start = -1
    else:
        shift = b["start"] - a["start"]
        rebuilt = shift > 2 and b["start"] >= a["year"]
        start = 0 if shift == 0 else 1 if abs(shift) <= 2 else 3 if rebuilt else 2
    same = lambda key: -1 if not a[key] or not b[key] else int(a[key] != b[key])  # noqa: E731
    furnaces = -1 if np.isnan(a["furnaces"]) or np.isnan(b["furnaces"]) else int(a["furnaces"] != b["furnaces"])
    one_period = (a["year"] <= 2019) == (b["year"] <= 2019)
    return (
        name, municipality, start, log_gap(a["capacity"], b["capacity"], (0.01, 0.105, 0.35)), furnaces, same("furnace_type"),
        same("method"), same("facility_type"), log_gap(a["throughput"], b["throughput"], (0.05, 0.15, 0.5)),
        same("code") if one_period else -1,
    )


def allowed(pattern: tuple[int, ...], rule: str) -> bool:
    name, _, start, capacity, furnaces = pattern[:5]
    if rule == "loose":
        return True
    if rule == "base":
        return start != 3 or (capacity == 0 and furnaces == 0)
    return start not in (2, 3) and capacity not in (2, 3) and name != 4


def estimate_weights(patterns: Counter) -> tuple[float, list[np.ndarray]]:
    """Field weights by expectation maximization over all pairs of adjacent years."""
    levels = np.array(list(patterns))
    counts = np.array([patterns[key] for key in patterns], dtype=float)

    def tally(weight: np.ndarray) -> list[np.ndarray]:
        tables = [np.array([weight[levels[:, f] == level].sum() + 0.5 for level in range(size)]) for f, size in enumerate(LEVELS)]
        return [table / table.sum() for table in tables]

    def log_likelihood(tables: list[np.ndarray]) -> np.ndarray:
        return sum(np.where(levels[:, f] >= 0, np.log(table[np.maximum(levels[:, f], 0)]), 0) for f, table in enumerate(tables))

    unmatched, matched = tally(counts), [np.array(values) for values in START_M]
    share = 1200 * 19 / counts.sum()
    for _ in range(500):
        yes, no = np.log(share) + log_likelihood(matched), np.log1p(-share) + log_likelihood(unmatched)
        probability = 1 / (1 + np.exp(no - yes))
        updated = float((counts * probability).sum() / counts.sum())
        matched, unmatched = tally(counts * probability), tally(counts * (1 - probability))
        converged, share = abs(updated - share) < 1e-12, updated
        if converged:
            break
    return float(np.log(share / (1 - share))), [np.log(m / u) for m, u in zip(matched, unmatched)]


# --------------------------------------------------------------------- linking
def best_links(gain: np.ndarray) -> list[tuple[int, int]]:
    """One-to-one links with the largest total gain; a pair without a gain stays unlinked."""
    if gain.size == 0:
        return []
    rows, columns = linear_sum_assignment(-np.where(gain > 0, gain, 0.0))
    return [(i, j) for i, j in zip(rows, columns) if gain[i, j] > 0]


class Linker:
    def __init__(self, records: pd.DataFrame):
        self.records = records
        self.rows = describe(records)
        self.index = {key: group.index.to_numpy() for key, group in records.groupby(["prefecture", "fiscal_year"])}
        self.prefectures = sorted(records["prefecture"].unique())
        self.blocks, patterns = {}, Counter()
        for prefecture in self.prefectures:
            for year in YEARS[:-1]:
                old, new = (self.index.get((prefecture, y), np.array([], int)) for y in (year, year + 1))
                table = [[compare(self.rows[i], self.rows[j]) for j in new] for i in old]
                self.blocks[prefecture, year] = (old, new, table)
                for line in table:
                    patterns.update(line)
        self.prior, self.weights = estimate_weights(patterns)

    def score(self, pattern: tuple[int, ...]) -> float:
        return self.prior + sum(self.weights[f][level] for f, level in enumerate(pattern) if level >= 0)

    def link(self, rule: str, minimum: float) -> np.ndarray:
        following: dict[int, int] = {}
        previous: dict[int, int] = {}
        for old, new, table in self.blocks.values():
            if len(old) and len(new):
                gain = np.array([[self.score(p) - minimum if allowed(p, rule) else -np.inf for p in line] for line in table])
                for i, j in best_links(gain):
                    following[old[i]], previous[new[j]] = new[j], old[i]
        while self.bridge_gaps(rule, minimum, following, previous):
            pass
        history = np.full(len(self.rows), -1)
        for start in (i for i in range(len(self.rows)) if i not in previous):
            node = start
            while True:
                history[node] = start
                if node not in following:
                    break
                node = following[node]
        if (history < 0).any() or pd.DataFrame({"h": history, "y": self.records["fiscal_year"]}).duplicated().any():
            raise ValueError("A history has two records in one year or a record has no history")
        return history

    def bridge_gaps(self, rule: str, minimum: float, following: dict[int, int], previous: dict[int, int]) -> int:
        """Join chain ends to later chain starts; each extra missing year halves the odds."""
        def chain(node: int, step: dict[int, int]) -> list[int]:
            nodes = [node]
            while nodes[-1] in step and len(nodes) < 3:
                nodes.append(step[nodes[-1]])
            return nodes

        added = 0
        for prefecture in self.prefectures:
            rows = np.concatenate([self.index.get((prefecture, year), np.array([], int)) for year in YEARS]).astype(int)
            ends = [i for i in rows if i not in following and self.rows[i]["year"] < 2023]
            starts = [i for i in rows if i not in previous and self.rows[i]["year"] > 2006]
            if not ends or not starts:
                continue
            gain = np.full((len(ends), len(starts)), -np.inf)
            before, after = {i: chain(i, previous) for i in ends}, {j: chain(j, following) for j in starts}
            for x, end in enumerate(ends):
                for z, begin in enumerate(starts):
                    gap = self.rows[begin]["year"] - self.rows[end]["year"]
                    if gap < 1 or not allowed(compare(self.rows[end], self.rows[begin]), rule):
                        continue
                    best = max(self.score(compare(self.rows[i], self.rows[j])) for i in before[end] for j in after[begin])
                    gain[x, z] = best - np.log(2) * (gap - 1) - minimum
            for x, z in best_links(gain):
                following[ends[x]], previous[starts[z]] = starts[z], ends[x]
                added += 1
        return added


# --------------------------------------------------------------------- results
def coverage_split(records: pd.DataFrame, history: pd.Series) -> dict[str, float]:
    generator = records["power_capacity_kw"].fillna(0).gt(0)
    first, last = (generator[records["fiscal_year"].eq(year)].groupby(history).first() for year in (2005, 2024))
    both = first.index.intersection(last.index)
    new, gone = last.index.difference(both), first.index.difference(both)
    parts = {
        "both_points": 100 * (last[both].mean() - first[both].mean()),
        "appearing_points": 100 * len(new) / len(last) * (last[new].mean() - last[both].mean()),
        "disappearing_points": 100 * len(gone) / len(first) * (first[both].mean() - first[gone].mean()),
    }
    if not np.isclose(sum(parts.values()), 100 * (last.mean() - first.mean())):
        raise ValueError("The three groups do not sum to the change")
    return {"histories": history.nunique(), "both": len(both), "appearing": len(new), "disappearing": len(gone), **parts}


def adjacent_links(records: pd.DataFrame, history: pd.Series) -> set[tuple[int, int]]:
    ordered = pd.DataFrame({"h": history, "y": records["fiscal_year"]}).sort_values(["h", "y"])
    after = ordered.shift(-1)
    linked = ordered["h"].eq(after["h"]) & after["y"].eq(ordered["y"] + 1)
    return set(zip(ordered.index[linked], np.roll(ordered.index, -1)[linked]))


def split_gains(records: pd.DataFrame, history: pd.Series) -> pd.DataFrame:
    """The thesis lineages that gained a generator between FY2005 and FY2024: does this linkage keep them whole?

    A lineage counts as rebuilt when its reported start year moved by three years or more.
    """
    table = records.assign(history=history, generator=records["power_capacity_kw"].fillna(0).gt(0))
    first, last = (table[table["fiscal_year"].eq(year)].set_index("stable_site_id") for year in (2005, 2024))
    both = first.index.intersection(last.index)
    gained = both[~first.loc[both, "generator"] & last.loc[both, "generator"]]
    whole = first.loc[gained, "history"].eq(last.loc[gained, "history"])
    rebuilt = (last.loc[gained, "year_started"] - first.loc[gained, "year_started"]).ge(3)
    return pd.DataFrame(
        [
            ("gained_generator_kept_as_one_history", int(whole.sum()), len(gained)),
            ("gained_generator_split_in_two", int((~whole).sum()), len(gained)),
            ("gained_generator_split_and_rebuilt", int((~whole & rebuilt).sum()), int((~whole).sum())),
        ],
        columns=["measure", "value", "of"],
    )


def main() -> int:
    records = read_records()
    linker = Linker(records)
    current = records["stable_site_id"]
    ours = adjacent_links(records, current)
    rows = [{"version": "Lineages used in the thesis", **coverage_split(records, current)}]
    for label, (rule, minimum) in VERSIONS.items():
        history = pd.Series(linker.link(rule, minimum), index=records.index)
        links = adjacent_links(records, history)
        if rule == "base":
            gains = split_gains(records, history)
        rows.append({
            "version": label,
            **coverage_split(records, history),
            "thesis_adjacent_links_also_found_pct": 100 * len(ours & links) / len(ours),
            "its_adjacent_links_also_in_thesis_pct": 100 * len(ours & links) / len(links),
        })
    table = pd.DataFrame(rows)
    table.to_csv(SPLIT_CSV, index=False, float_format="%.10g")
    gains.to_csv(GAINS_CSV, index=False)
    REPORT_MD.write_text("\n".join([
        "# Second Record Linkage",
        "",
        "Generated by `code/analysis/13_second_record_linkage.py`. A sensitivity check with a different",
        "method, not an independent validation of the links. The thesis results use the first row.",
        "",
        table.to_markdown(index=False, floatfmt=".2f"),
        "",
        f"Records linked: {len(records):,}. The split is the change in the share of records with a generator,",
        "FY2005 to FY2024, in percentage points (Melitz-Polanec).",
        "",
        "The main version keeps {} of the {} lineages that gained a generator as one history. Of the {} it splits, {} report".format(
            gains.loc[0, "value"], gains.loc[0, "of"], gains.loc[1, "value"], gains.loc[2, "value"]),
        "a start year that moved by three years or more, so it counts them as new facilities.",
    ]) + "\n", encoding="utf-8")
    write_stage_manifest(
        "13_second_record_linkage",
        inputs=["data/raw/facility_annual", "data/processed/incineration_panel.csv", "data/processed/incineration_panel_identified.csv"],
        outputs=[str(path.relative_to(REPO_ROOT)) for path in (SPLIT_CSV, GAINS_CSV, REPORT_MD)],
        metadata={"records": int(len(records))},
    )
    print(f"Wrote {SPLIT_CSV.name} and {REPORT_MD.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
