#!/usr/bin/env python3
"""Checks that use the survey's facility-change field and other unused evidence.

Every annual workbook has a field (施設の改廃) in which the owner reports whether
a facility is new, suspended, closed, transferred, or changed in capacity. The
record linkage does not read it. This stage attaches the field to the identified
panel and reports:

1. How often appearing lineages were reported as new and disappearing lineages
   as closed, with a random-cut baseline and the possible missed links set apart.
2. The same contrast from the yearly reports alone, without any linkage.
3. What the gained generators are: rebuilt, still being built, small units, or
   larger units added without a reported rebuild. The coverage split is repeated
   without generators of 350 kW or less and on records with waste only.
4. Municipality codes where a facility was reported closed and a new one began
   within a few years, with and without a generator before and after.
5. How the thesis counts reconcile with the Ministry's published FY2024 counts.
6. What happened to the large FY2005 facilities that did not generate, where the
   waste totals changed, and a simple benchmark for older large facilities.
7. Checks asked for in review: how much of the rise in facility coverage remains
   at the FY2005 size mix, the turnover share of facility coverage under three
   reference choices, the electricity of continuing lineages on all records and
   within the bounds, the measured heating value beside the calculated one, and
   FY2005 capacities that appear to describe one furnace.

The reports come from the owners in the same survey. They support a reading of
the turnover and verify no opening or closure. No sample, link, or headline
result changes here.

Outputs: data/processed/facility_change_field.csv,
output/facility_change_by_year.csv, output/facility_change_counts.csv,
output/generator_gain_classification.csv and output/facility_change_checks.md.
"""

from __future__ import annotations

import importlib.util
import unicodedata
import warnings
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np
import pandas as pd

from identity_utils import _record_fingerprint
from panel_utils import (
    HEATING_VALUE_CEIL_MJ_KG,
    HEATING_VALUE_FLOOR_MJ_KG,
    OUTPUT_DIR,
    load_panel,
    write_stage_manifest,
)

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
PROCESSED = REPO_ROOT / "data" / "processed"
OUT = Path(OUTPUT_DIR)
FIELD_CSV = PROCESSED / "facility_change_field.csv"
BY_YEAR_CSV = OUT / "facility_change_by_year.csv"
COUNTS_CSV = OUT / "facility_change_counts.csv"
GAINS_CSV = OUT / "generator_gain_classification.csv"
REPORT_MD = OUT / "facility_change_checks.md"

NEW, OPERATING, BUILDING = "新設", "新規稼働", "建設中"
CLOSED, SUSPENDED, TRANSFERRED = "廃止", "休止", "移管"
SMALL_KW = 350
KCAL_LAST_YEAR = 2006
LARGE_T_DAY = 100


def load_stage(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPT_DIR / filename)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {filename}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LINKS = load_stage("11_link_and_turnover_checks.py", "link_stage")


# ------------------------------------------------------------ attach the field
def read_change_field() -> pd.DataFrame:
    """Read the field from the 20 raw workbooks, in the parser's row order."""
    parser = load_stage("02_parse_facility_panel.py", "parse_stage")
    fields = tuple(parser.STANDARDIZED_FIELDS)
    # The workbooks give a calculated heating value, which the parser keeps, and a
    # measured one in the next column.
    parser.COLUMN_DEFS = [*parser.COLUMN_DEFS, ("facility_change", ["改廃"]), ("measured_heating_value", ["実測値"])]
    parser.STANDARDIZED_FIELDS = (*fields, "facility_change", "measured_heating_value")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        raw = pd.concat([parser.parse_year(year) for year in parser.CANONICAL_FISCAL_YEARS], ignore_index=True)
    raw["facility_change"] = [
        unicodedata.normalize("NFKC", value).replace(" ", "").strip() if isinstance(value, str) else ""
        for value in raw["facility_change"]
    ]
    kcal = raw["fiscal_year"].le(KCAL_LAST_YEAR)  # these workbooks state kcal/kg in the column header
    raw["measured_mj_kg"] = pd.to_numeric(raw["measured_heating_value"], errors="coerce") * np.where(kcal, 4.184, 1) / 1000
    return raw


def attach_change_field(panel: pd.DataFrame) -> pd.DataFrame:
    raw = read_change_field()
    parsed = pd.read_csv(PROCESSED / "incineration_panel.csv", encoding="utf-8-sig", low_memory=False)
    same = (
        len(raw) == len(parsed)
        and raw["fiscal_year"].eq(parsed["fiscal_year"]).all()
        and np.allclose(raw["throughput_t_year"].fillna(-1), parsed["throughput_t_year"].fillna(-1))
        and np.allclose(raw["capacity_t_day"].fillna(-1), parsed["capacity_t_day"].fillna(-1))
    )
    if not same:
        raise ValueError("The workbooks and incineration_panel.csv are not in the same row order")
    # The identity stage hashes each source row and keeps the first of identical rows.
    source = pd.read_csv(
        PROCESSED / "incineration_panel.csv", low_memory=False, dtype={"facility_code": "string", "muni_code": "string"}
    )
    columns = list(source.columns)
    identifiers = source.apply(lambda row: "record_" + _record_fingerprint(row, columns)[:20], axis=1)
    lookup = pd.DataFrame(
        {"source_record_id": identifiers, "facility_change": raw["facility_change"], "measured_mj_kg": raw["measured_mj_kg"]}
    ).drop_duplicates("source_record_id")
    frame = panel.merge(lookup, on="source_record_id", how="left", validate="one_to_one", indicator="matched")
    if not frame.pop("matched").eq("both").all():
        raise ValueError("Some panel records have no row in the raw workbooks")
    return frame


def prepare(frame: pd.DataFrame) -> pd.DataFrame:
    frame = LINKS.prepare(frame)
    status = frame["facility_change"]
    frame["reported_new"] = status.str.contains(NEW)
    frame["reported_operating"] = status.str.contains(OPERATING)
    frame["reported_closed"] = status.str.contains(CLOSED)
    frame["shared_output"] = frame["generates"] & ~frame["has_generator"]
    return frame.sort_values(["stable_site_id", "fiscal_year"]).reset_index(drop=True)


class Endpoints:
    """FY2005 and FY2024 records by lineage and the three endpoint groups."""

    def __init__(self, frame: pd.DataFrame, lineage: pd.Series | None = None):
        ids = frame["stable_site_id"] if lineage is None else lineage
        self.first = frame[frame["fiscal_year"].eq(2005)].set_index(ids[frame["fiscal_year"].eq(2005)])
        self.last = frame[frame["fiscal_year"].eq(2024)].set_index(ids[frame["fiscal_year"].eq(2024)])
        if self.first.index.has_duplicates or self.last.index.has_duplicates:
            raise ValueError("A lineage has two records in one endpoint year")
        self.both = self.first.index.intersection(self.last.index)
        self.appearing = self.last.index.difference(self.first.index)
        self.disappearing = self.first.index.difference(self.last.index)

    def split(self, first: pd.Series, last: pd.Series) -> dict[str, float]:
        """Split the change in a facility share (points) between the three groups."""
        stay = 100 * (last[self.both].mean() - first[self.both].mean())
        new = 100 * len(self.appearing) / len(last) * (last[self.appearing].mean() - last[self.both].mean())
        gone = 100 * len(self.disappearing) / len(first) * (first[self.both].mean() - first[self.disappearing].mean())
        total = 100 * (last.mean() - first.mean())
        if not np.isclose(stay + new + gone, total):
            raise ValueError("The three groups do not sum to the change")
        return {"both": stay, "appearing": new, "disappearing": gone, "total": total}


# ------------------------------------------------------ 1. reports and lineages
def same_year_pairs(frame: pd.DataFrame, ends: Endpoints) -> dict[str, str]:
    """Missed links whose old and new rows stand in the same workbook.

    The search in 11_link_and_turnover_checks.py starts one year after a lineage
    ends. When a facility moves to another public body, the workbook can list the
    old row (no waste) and the new row together, and the old row can be blank.
    The rule is the same, with a gap of zero years, no waste in the old row, and
    the last reported characteristics of each lineage. Names settle ties.
    """
    histories = frame.groupby("stable_site_id")
    columns = ["fiscal_year", "prefecture", "facility_name", "year_started", "n_furnaces", "capacity_t_day", "waste_t"]
    # first() and last() skip blanks, so each value is the nearest reported one.
    opening = histories[columns].first().loc[ends.appearing].reset_index()
    closing = histories[columns].last().loc[ends.disappearing].loc[lambda x: x["waste_t"].eq(0)].reset_index()
    pairs = opening.merge(closing, on=["prefecture", "fiscal_year", "year_started", "n_furnaces"], suffixes=("", "_before"))
    pairs = pairs[(pairs["capacity_t_day"] / pairs["capacity_t_day_before"] - 1).abs().le(0.02)].copy()
    pairs["name"] = [
        SequenceMatcher(None, new, old, autojunk=False).ratio()
        for new, old in zip(pairs["facility_name"], pairs["facility_name_before"])
    ]
    links: dict[str, str] = {}
    for row in pairs.sort_values(["name", "stable_site_id"], ascending=[False, True]).itertuples():
        if row.stable_site_id not in links and row.stable_site_id_before not in links.values():
            links[row.stable_site_id] = row.stable_site_id_before
    return links


def random_cut(frame: pd.DataFrame, lineages: pd.Index) -> tuple[float, float]:
    """Share of lineages in both years that would carry a report if cut at random.

    Each history is cut once, with every year from 2006 to 2024 equally likely.
    The later part carries a report of a new facility if one falls in or after
    the cut year, the earlier part a closure if one falls before it.
    """
    rows = frame[frame["stable_site_id"].isin(lineages)]
    last_new = rows[rows["reported_new"] & rows["fiscal_year"].gt(2005)].groupby("stable_site_id")["fiscal_year"].max()
    first_closed = rows[rows["reported_closed"]].groupby("stable_site_id")["fiscal_year"].min()
    return (
        100 * float((last_new - 2005).sum()) / 19 / len(lineages),
        100 * float((2024 - first_closed).sum()) / 19 / len(lineages),
    )


def lineage_reports(frame: pd.DataFrame, ends: Endpoints) -> list[tuple]:
    later = frame[frame["fiscal_year"].gt(2005)]
    new = set(later.loc[later["reported_new"], "stable_site_id"])
    closed = set(frame.loc[frame["reported_closed"], "stable_site_id"])
    histories = frame.groupby("stable_site_id")
    opened_new = histories["reported_new"].first()
    last_seen = histories["fiscal_year"].max()
    within = lambda index, reported: index[index.isin(reported)]  # noqa: E731
    appearing_new, disappearing_closed = within(ends.appearing, new), within(ends.disappearing, closed)
    generators = ends.last.loc[ends.appearing, "has_generator"]
    early = ends.disappearing[last_seen[ends.disappearing].le(2006)]
    never_new = ends.both[~ends.both.isin(new)]

    near = LINKS.possible_missed_links(frame)
    pairs = dict(zip(near["stable_site_id"], near["stable_site_id_before"]))
    same_year = same_year_pairs(frame, ends)
    if set(pairs) & set(same_year):
        raise ValueError("A pair is counted twice")
    joined = {**pairs, **same_year}
    new_ids, old_ids = set(joined), set(joined.values())
    if len(old_ids) != len(joined):
        raise ValueError("The missed-link pairs are not one to one")
    old_start = ends.last.loc[ends.appearing, "year_started"].lt(2005)
    old_start = old_start.index[old_start]
    rest_new, rest_gone = ends.appearing[~ends.appearing.isin(new_ids)], ends.disappearing[~ends.disappearing.isin(old_ids)]
    seen_2009 = rest_gone[last_seen[rest_gone].ge(2009)]
    linked = Endpoints(frame, frame["stable_site_id"].replace(joined))
    split = linked.split(linked.first["has_generator"], linked.last["has_generator"])
    national = LINKS.turnover_split(frame.assign(stable_site_id=frame["stable_site_id"].replace(joined))).set_index("quantity")
    shares = national.loc["mwh_per_t_all_waste"]

    # Points of the coverage rise that come from the lineages carrying a report.
    stay_last, stay_first = ends.last.loc[ends.both, "has_generator"].mean(), ends.first.loc[ends.both, "has_generator"].mean()
    from_new = 100 * (ends.last.loc[appearing_new, "has_generator"] - stay_last).sum() / len(ends.last)
    from_closed = 100 * (stay_first - ends.first.loc[disappearing_closed, "has_generator"]).sum() / len(ends.first)
    base = ends.split(ends.first["has_generator"], ends.last["has_generator"])
    cut_new, cut_closed = random_cut(frame, ends.both)
    before, after = ends.first.loc[never_new, "has_generator"], ends.last.loc[never_new, "has_generator"]
    return [
        ("appearing_reported_new", len(appearing_new), len(ends.appearing)),
        ("appearing_reported_new_in_first_record", int(opened_new[ends.appearing].sum()), len(appearing_new)),
        ("appearing_generators_reported_new", int(generators[generators].index.isin(new).sum()), int(generators.sum())),
        ("disappearing_reported_closed", len(disappearing_closed), len(ends.disappearing)),
        ("disappearing_last_seen_before_closures_were_marked", len(early), len(ends.disappearing)),
        ("disappearing_reported_closed_when_markable", int((~disappearing_closed.isin(early)).sum()), len(ends.disappearing) - len(early)),
        ("both_years_reported_new", int(ends.both.isin(new).sum()), len(ends.both)),
        ("both_years_reported_closed", int(ends.both.isin(closed).sum()), len(ends.both)),
        ("both_years_reported_closed_in_fy2024", int(ends.last.loc[ends.both, "reported_closed"].sum()), len(ends.both)),
        ("never_reported_new_generators_fy2005", int(before.sum()), len(never_new)),
        ("never_reported_new_generators_fy2024", int(after.sum()), len(never_new)),
        ("never_reported_new_rise_points", 100 * float(after.mean() - before.mean()), len(never_new)),
        ("points_from_reported_lineages", from_new + from_closed, base["appearing"] + base["disappearing"]),
        ("random_cut_later_part_reported_new_pct", cut_new, len(ends.both)),
        ("random_cut_earlier_part_reported_closed_pct", cut_closed, len(ends.both)),
        ("missed_links_near_reported_new_or_closed", int(len(set(pairs) & new) + len(set(pairs.values()) & closed)), len(pairs)),
        ("missed_links_same_year", len(same_year), len(joined)),
        *((f"missed_links_same_year_{int(year)}", int(count), len(same_year)) for year, count in
          frame.drop_duplicates("stable_site_id").set_index("stable_site_id").loc[list(same_year), "fiscal_year"].value_counts().sort_index().items()),
        ("early_start_appearing_explained_by_pairs", int(old_start.isin(new_ids).sum()), len(old_start)),
        ("never_reported_new_in_pairs", int(len(new_ids - new)), int((~ends.appearing.isin(new)).sum())),
        ("outside_pairs_appearing_reported_new", int(rest_new.isin(new).sum()), len(rest_new)),
        ("outside_pairs_disappearing_reported_closed_from_fy2009", int(seen_2009.isin(closed).sum()), len(seen_2009)),
        ("joined_both", len(linked.both), np.nan),
        ("joined_appearing", len(linked.appearing), np.nan),
        ("joined_disappearing", len(linked.disappearing), np.nan),
        *((f"joined_{name}_points", value, np.nan) for name, value in split.items()),
        ("joined_national_turnover_share_pct", shares["turnover_share_pct"], np.nan),
        ("joined_national_turnover_share_first_year_reference_pct", shares["turnover_share_first_year_reference_pct"], np.nan),
        ("joined_national_turnover_share_average_reference_pct", shares["turnover_share_average_reference_pct"], np.nan),
    ]


# -------------------------------------------------------- 2. without any linkage
def reports_by_year(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for year, records in frame.groupby("fiscal_year"):
        opening, closing = records[records["reported_operating"]], records[records["reported_closed"]]
        prefectural = records["muni_code"].astype(str).str.replace(".0", "", regex=False).str.fullmatch(r"\d{1,2}000")
        empty_transfer = records["facility_change"].str.contains(TRANSFERRED) & records["capacity_t_day"].isna()
        counted = records[~records["reported_closed"] & ~prefectural & ~empty_transfer]
        rows.append(
            {
                "fiscal_year": year,
                "records": len(records),
                "reported_new": int(records["reported_new"].sum()),
                "newly_operating": len(opening),
                "newly_operating_with_generator": int(opening["has_generator"].sum()),
                "reported_closed": len(closing),
                "closed_with_generator": int(closing["has_generator"].sum()),
                "reported_suspended": int(records["facility_change"].str.contains(SUSPENDED).sum()),
                "records_by_ministry_rule": len(counted),
            }
        )
    return pd.DataFrame(rows)


def link_free_counts(frame: pd.DataFrame) -> list[tuple]:
    opening, closing = frame[frame["reported_operating"]], frame[frame["reported_closed"]]
    large = opening[opening["capacity_t_day"].ge(LARGE_T_DAY)]
    year_before = frame.groupby("stable_site_id")["has_generator"].shift(1)
    earlier = year_before[closing.drop_duplicates("stable_site_id").index].dropna().astype(bool)
    return [
        ("newly_operating_with_generator", int(opening["has_generator"].sum()), len(opening)),
        ("newly_operating_100t_with_generator", int(large["has_generator"].sum()), len(large)),
        ("closing_with_generator", int(closing["has_generator"].sum()), len(closing)),
        ("closing_with_generator_the_year_before", int(earlier.sum()), len(earlier)),
        ("newly_operating_repeated_lineages", int(opening["stable_site_id"].duplicated().sum()), len(opening)),
        ("closing_repeated_lineages", int(closing["stable_site_id"].duplicated().sum()), len(closing)),
    ]


# ------------------------------------------------- 3. what gained generators are
def generator_gains(frame: pd.DataFrame, ends: Endpoints) -> pd.DataFrame:
    """Classify every lineage that first reported a generator after a record without one."""
    rows = []
    for lineage, history in frame.groupby("stable_site_id"):
        if history["has_generator"].iloc[0] or not history["has_generator"].any():
            continue
        event = history[history["has_generator"]].iloc[0]
        before = history[history["fiscal_year"].lt(event["fiscal_year"])]
        started = before["year_started"].dropna()
        shift = history["year_started"].iloc[-1] - started.iloc[0] if len(started) else np.nan
        operated = int(before["processes_waste"].sum())
        if shift >= 3:
            kind = "Rebuilt (start year moved three years or more)"
        elif operated == 0 or event["fiscal_year"] - event["year_started"] <= 1:
            kind = "New plant recorded before its generator"
        elif event["installed_kw"] <= SMALL_KW:
            kind = f"Unit of {SMALL_KW} kW or less, no reported rebuild"
        else:
            kind = "Larger unit, no reported rebuild"
        rows.append(
            {
                "stable_site_id": lineage,
                "first_fiscal_year": int(history["fiscal_year"].iloc[0]),
                "event_fiscal_year": int(event["fiscal_year"]),
                "capacity_t_day": event["capacity_t_day"],
                "event_kw": event["installed_kw"],
                "operating_records_before": operated,
                "start_year_shift": shift,
                "reported_new_ever": bool(history["reported_new"].any()),
                "class": kind,
                "gained_between_endpoints": bool(
                    lineage in ends.both
                    and not ends.first.loc[lineage, "has_generator"]
                    and ends.last.loc[lineage, "has_generator"]
                ),
            }
        )
    return pd.DataFrame(rows)


def endpoint_gain_counts(ends: Endpoints) -> list[tuple]:
    first, last = ends.first.loc[ends.both], ends.last.loc[ends.both]
    gained = ends.both[~first["has_generator"] & last["has_generator"]]
    before, after = first.loc[gained], last.loc[gained]
    shift = after["year_started"] - before["year_started"]
    rebuilt, small = shift.ge(3), after["installed_kw"].le(SMALL_KW)
    if (rebuilt & small).any():
        raise ValueError("A rebuilt lineage has a small unit; the classes overlap")
    unbuilt = ~before["processes_waste"] & before["year_started"].ge(2005) & ~rebuilt
    other = ~(rebuilt | small | unbuilt)
    merged = other & after["n_furnaces"].gt(before["n_furnaces"])  # one row now covers several units
    size = lambda rows: rows["installed_kw"] / rows["capacity_t_day"]  # noqa: E731
    everyone = ends.last[ends.last["has_generator"]]
    rows = [
        ("gained_rebuilt", int(rebuilt.sum()), len(gained)),
        ("gained_small_unit", int(small.sum()), len(gained)),
        ("gained_under_construction_in_fy2005", int(unbuilt.sum()), len(gained)),
        ("gained_by_merged_record", int(merged.sum()), len(gained)),
        ("gained_larger_unit_no_rebuild", int((other & ~merged).sum()), len(gained)),
        ("gained_small_unit_minimum_kw", float(after.loc[small, "installed_kw"].min()), int(small.sum())),
        ("gained_small_unit_maximum_kw", float(after.loc[small, "installed_kw"].max()), int(small.sum())),
        ("gained_small_unit_maximum_share_of_median_size_pct", 100 * float(size(after[small]).max() / size(everyone).median()), int(small.sum())),
        ("gained_larger_unit_no_rebuild_kw", float(after.loc[other & ~merged, "installed_kw"].min()), int((other & ~merged).sum())),
    ]
    same = ends.both[(first["asset_episode_id"] == last["asset_episode_id"]).to_numpy()]
    for threshold in (SMALL_KW, 500, 1000):
        old, new = ends.first["installed_kw"].gt(threshold), ends.last["installed_kw"].gt(threshold)
        parts = ends.split(old, new)
        rows += [(f"above_{threshold}kw_{name}_points", value, np.nan) for name, value in parts.items()]
        rows.append((f"above_{threshold}kw_same_episode_points", 100 * float(new[same].mean() - old[same].mean()), len(same)))
    return rows


def active_split(frame: pd.DataFrame, ends: Endpoints) -> list[tuple]:
    active = Endpoints(frame[frame["processes_waste"]].reset_index(drop=True))
    parts = active.split(active.first["has_generator"], active.last["has_generator"])
    first, last = ends.first.loc[ends.both], ends.last.loc[ends.both]
    idle = ~last["processes_waste"]
    status = last.loc[idle, "facility_change"]
    fall = first["waste_t"].sum() - last["waste_t"].sum()
    same = (first["asset_episode_id"] == last["asset_episode_id"]).to_numpy()
    bounded = lambda rows: rows["output_mwh"].where(rows["generates_within_bounds"], 0.0).sum()  # noqa: E731
    stopped_last = frame.groupby("stable_site_id").tail(1).set_index("stable_site_id")["processes_waste"]
    return [
        ("active_share_fy2005_pct", 100 * float(active.first["has_generator"].mean()), len(active.first)),
        ("active_share_fy2024_pct", 100 * float(active.last["has_generator"].mean()), len(active.last)),
        *((f"active_{name}_points", value, np.nan) for name, value in parts.items()),
        ("both_years_idle_in_fy2024", int(idle.sum()), len(ends.both)),
        ("both_years_idle_in_fy2024_suspended", int(status.str.contains(SUSPENDED).sum()), int(idle.sum())),
        ("disappearing_no_waste_in_last_record", int((~stopped_last[ends.disappearing]).sum()), len(ends.disappearing)),
        ("both_years_waste_fall_at_idle_lineages_pct", 100 * float(first.loc[idle, "waste_t"].sum() / fall), int(idle.sum())),
        ("both_years_waste_fall_where_still_operating_pct",
         100 * float(1 - last.loc[~idle, "waste_t"].sum() / first.loc[~idle, "waste_t"].sum()), int((~idle).sum())),
        ("same_episode_generation_change_pct", 100 * float(bounded(last[same]) / bounded(first[same]) - 1), int(same.sum())),
        ("changed_episode_generation_ratio", float(bounded(last[~same]) / bounded(first[~same])), int((~same).sum())),
    ]


# --------------------------------------------- 4. closures and new plants by place
# Incineration facilities at the end of each fiscal year, as printed in Figure 9 of the
# Ministry's FY2024 survey report (https://www.env.go.jp/content/000387426.pdf).
PUBLISHED_FACILITIES = {2015: 1141, 2016: 1120, 2017: 1103, 2018: 1082, 2019: 1070,
                        2020: 1055, 2021: 1027, 2022: 1016, 2023: 1004, 2024: 991}


def replacement_places(frame: pd.DataFrame, low: float, high: float, earliest: int = -3, latest: int = 1) -> pd.DataFrame:
    """Municipality codes where a reported closure and a new facility fall together.

    A new facility is a lineage reported as new whose first operating record with
    a start year of 2006 or later lies within a year of that start year. The start
    year is a calendar year, so a facility opened in January to March first
    appears one fiscal year earlier. A closed one is a lineage reported as closed
    that processed no waste after some year before FY2024. They are paired when
    the prefecture and municipality code agree and the last operating year of the
    old facility lies between three years before and one year after the first of
    the new one. The Tokyo 23-ward union,
    which runs many facilities under one code, is left out.
    """
    active = frame[frame["processes_waste"]]
    histories = active.groupby("stable_site_id")
    old = histories.tail(1).set_index("stable_site_id")
    old["generator_ever"] = histories["has_generator"].any()
    closed = frame.groupby("stable_site_id")["reported_closed"].any()
    old = old[old["fiscal_year"].lt(2024) & closed[old.index]]
    old = old[~old["facility_type"].astype(str).str.contains("破砕")]

    recent = active[active["year_started"].ge(2006)]
    new = recent.groupby("stable_site_id").head(1).set_index("stable_site_id")
    new["generator_soon"] = recent.groupby("stable_site_id").head(2).groupby("stable_site_id")["has_generator"].any()
    near_start = (frame["fiscal_year"] - frame["year_started"]).between(-6, 2)
    reported = frame.loc[frame["reported_new"] & near_start, "stable_site_id"].unique()
    new = new[new.index.isin(reported) & (new["fiscal_year"] - new["year_started"]).between(-1, 1)]
    new = new[new["capacity_t_day"].ge(low) & new["capacity_t_day"].lt(high)]
    new = new[~new["facility_name"].astype(str).str.contains("二十三区")]

    keys = ["prefecture", "muni_code"]
    pairs = new.reset_index().merge(old.reset_index(), on=keys, suffixes=("", "_old"))
    gap = pairs["fiscal_year_old"] - pairs["fiscal_year"]
    pairs = pairs[gap.between(earliest, latest) & pairs["stable_site_id"].ne(pairs["stable_site_id_old"])]
    return pairs.groupby(keys).agg(
        closed_facilities=("stable_site_id_old", "nunique"),
        new_facilities=("stable_site_id", "nunique"),
        generator_before=("generator_ever_old" if "generator_ever_old" in pairs else "generator_ever", "max"),
        generator_after=("generator_soon", "max"),
        largest_closed_t_day=("capacity_t_day_old", "max"),
        largest_new_t_day=("capacity_t_day", "max"),
    )


def replacement_counts(frame: pd.DataFrame) -> list[tuple]:
    rows = []
    for label, low, high in (("70t", 70, np.inf), ("100t", 100, np.inf), ("under_70t", 0, 70)):
        places = replacement_places(frame, low, high)
        rows += [
            (f"replacement_{label}_generator_before", int(places["generator_before"].sum()), len(places)),
            (f"replacement_{label}_generator_after", int(places["generator_after"].sum()), len(places)),
            (f"replacement_{label}_lost_generator", int((places["generator_before"] & ~places["generator_after"]).sum()), len(places)),
            (f"replacement_{label}_none_before_generator_after", int((~places["generator_before"] & places["generator_after"]).sum()),
             int((~places["generator_before"]).sum())),
            (f"replacement_{label}_closed_one_of_100t", int(places["largest_closed_t_day"].ge(LARGE_T_DAY).sum()), len(places)),
        ]
    for earliest, latest in ((-1, 1), (-2, 2), (-5, 3)):
        places = replacement_places(frame, 70, np.inf, earliest, latest)
        label = f"replacement_70t_window_{abs(earliest)}_{latest}"
        rows += [(f"{label}_generator_before", int(places["generator_before"].sum()), len(places)),
                 (f"{label}_generator_after", int(places["generator_after"].sum()), len(places))]
    # The comparison: facilities that kept running without a generator, year by year.
    history = frame.groupby("stable_site_id")
    following = pd.DataFrame({name: history[name].shift(-1) for name in ("fiscal_year", "has_generator", "year_started", "reported_new")})
    for label, low in (("70t", 70), ("100t", 100)):
        at_risk = frame[
            ~frame["has_generator"] & frame["processes_waste"] & frame["capacity_t_day"].ge(low)
            & (frame["fiscal_year"] - frame["year_started"]).ge(2) & following["fiscal_year"].eq(frame["fiscal_year"] + 1)
        ]
        ahead = following.loc[at_risk.index]
        rebuilt = (ahead["year_started"] - at_risk["year_started"]).ge(5) | ahead["reported_new"].astype(bool)
        rows.append((f"running_{label}_generator_next_year_no_rebuild",
                     int((ahead["has_generator"].astype(bool) & ~rebuilt).sum()), int((~rebuilt).sum())))
    # A place can hold more than one facility: another one may already have generated.
    places = replacement_places(frame, LARGE_T_DAY, np.inf)
    opened = frame[frame["processes_waste"] & frame["year_started"].ge(2006) & frame["capacity_t_day"].ge(LARGE_T_DAY)]
    opened = opened.groupby("stable_site_id").head(1).groupby(["prefecture", "muni_code"])["fiscal_year"].min()
    elsewhere = 0
    for place in places.index[~places["generator_before"]]:
        year_before = frame[
            frame["prefecture"].eq(place[0]) & frame["muni_code"].eq(place[1])
            & frame["fiscal_year"].eq(opened[place] - 1) & frame["processes_waste"]
        ]
        elsewhere += bool(year_before["has_generator"].any())
    rows.append(("replacement_100t_none_before_but_another_running_generator", elsewhere, int((~places["generator_before"]).sum())))
    # The same comparison with the size limit on the closed facility instead of the new one.
    by_closed = replacement_places(frame, 0, np.inf)
    by_closed = by_closed[by_closed["largest_closed_t_day"].ge(LARGE_T_DAY)]
    none_before = by_closed[~by_closed["generator_before"]]
    rows.append(("replacement_closed_100t_none_before_generator_after", int(none_before["generator_after"].sum()), len(none_before)))
    return rows


# ---------------------------------------------------- 5. the Ministry's own count
def ministry_reconciliation(frame: pd.DataFrame, ends: Endpoints, by_year: pd.DataFrame) -> list[tuple]:
    records = frame[frame["fiscal_year"].eq(2024)]
    prefectural = records["muni_code"].astype(str).str.replace(".0", "", regex=False).str.fullmatch(r"\d{1,2}000")
    closed = records["reported_closed"]
    counted = records[~closed & ~prefectural]
    normalized = lambda rows: rows["heat_util_status"].map(  # noqa: E731
        lambda value: unicodedata.normalize("NFKC", value).replace(" ", "").replace("\n", "") if isinstance(value, str) else ""
    )
    heat = normalized(counted)
    open_last = ends.last[~ends.last["reported_closed"]]
    open_ends = Endpoints(frame[~(frame["fiscal_year"].eq(2024) & frame["reported_closed"])].reset_index(drop=True))
    parts = open_ends.split(open_ends.first["has_generator"], open_ends.last["has_generator"])
    idle = records[~records["processes_waste"]]
    idle_status = idle["facility_change"]
    running = records[records["processes_waste"]]
    without = running[~running["generates"]]
    uses = ~normalized(without).isin(["", "無し"])
    offsite = normalized(without).str.contains("場外")
    old_large = without[without["capacity_t_day"].ge(LARGE_T_DAY) & without["year_started"].lt(2000)]
    total = running["waste_t"].sum()
    matched = by_year[by_year["fiscal_year"].ge(2015)].set_index("fiscal_year")["records_by_ministry_rule"]
    if {int(year): int(count) for year, count in matched.items()} != PUBLISHED_FACILITIES:
        raise ValueError("The Ministry's rule no longer gives the published yearly counts")
    return [
        ("fy2024_reported_closed", int(closed.sum()), len(records)),
        ("fy2024_reported_closed_with_waste", int((closed & records["processes_waste"]).sum()), int(closed.sum())),
        ("fy2024_reported_closed_in_both_years_lineages", int(ends.last.loc[ends.both, "reported_closed"].sum()), int(closed.sum())),
        ("fy2024_prefectural_open", int((prefectural & ~closed).sum()), len(records)),
        ("ministry_rule_records", len(counted), len(records)),
        ("ministry_rule_with_capacity", int(counted["has_generator"].sum()), len(counted)),
        ("ministry_rule_shared_generator", int(counted["shared_output"].sum()), len(counted)),
        ("ministry_rule_heat_use", int((~heat.isin(["", "無し"])).sum()), len(counted)),
        *((f"ministry_rule_records_fy{year}", int(count), np.nan) for year, count in matched.items()),
        ("fy2024_share_without_closed_pct", 100 * float(open_last["has_generator"].mean()), len(open_last)),
        *((f"without_closed_{name}_points", value, np.nan) for name, value in parts.items()),
        ("no_waste_fy2024_suspended", int(idle_status.str.contains(SUSPENDED).sum()), len(idle)),
        ("no_waste_fy2024_under_construction", int(idle_status.str.contains(BUILDING).sum()), len(idle)),
        ("no_waste_fy2024_closed", int(idle_status.str.contains(CLOSED).sum()), len(idle)),
        ("no_waste_fy2024_no_reason", int(idle_status.eq("").sum()), len(idle)),
        ("active_capacity_coverage_fy2024_pct",
         100 * float(running.loc[running["has_generator"], "capacity_t_day"].sum() / running["capacity_t_day"].sum()), len(running)),
        ("no_generation_some_heat_use", int(uses.sum()), len(without)),
        ("no_generation_some_heat_use_share_of_waste_pct", 100 * float(without.loc[uses, "waste_t"].sum() / total), int(uses.sum())),
        ("no_generation_onsite_hot_water", int(normalized(without).str.contains("場内温水").sum()), int(uses.sum())),
        ("no_generation_offsite_heat", int(offsite.sum()), len(without)),
        ("no_generation_offsite_heat_share_of_waste_pct", 100 * float(without.loc[offsite, "waste_t"].sum() / total), int(offsite.sum())),
        ("no_generation_no_heat_use", int((~uses).sum()), len(without)),
        ("no_generation_no_heat_use_share_of_waste_pct", 100 * float(without.loc[~uses, "waste_t"].sum() / total), int((~uses).sum())),
        ("old_large_no_generation_closed_in_fy2024", int(old_large["reported_closed"].sum()), len(old_large)),
        ("old_large_no_generation_no_heat_use", int((~uses[old_large.index]).sum()), len(old_large)),
    ]


# ------------------------------------ 6. large facilities, waste totals, benchmark
def large_facility_fates(frame: pd.DataFrame, ends: Endpoints) -> list[tuple]:
    ever_reported = frame["has_generator"].groupby(frame["stable_site_id"]).any()
    first, last = ends.first, ends.last
    start = first.index[first["capacity_t_day"].ge(LARGE_T_DAY) & first["processes_waste"] & ~first["generates"]]
    kept = start.intersection(last.index)
    now = last.loc[kept]
    running = kept[now["processes_waste"]]
    shift = last.loc[running, "year_started"] - first.loc[running, "year_started"]
    rebuilt = running[shift.ge(5)]
    unchanged = running.difference(rebuilt)
    generating = unchanged[last.loc[unchanged, "generates"]]
    rows = last.loc[generating]
    return [
        ("large_no_generation_fy2005_left", len(start) - len(kept), len(start)),
        ("large_no_generation_fy2005_left_ever_reported_generator", int(ever_reported.reindex(start.difference(kept)).sum()), len(start) - len(kept)),
        ("large_no_generation_fy2005_idle", int((~now["processes_waste"]).sum()), len(start)),
        ("large_no_generation_fy2005_running", len(running), len(start)),
        ("large_later_start_generating", int(last.loc[rebuilt, "generates"].sum()), len(rebuilt)),
        ("large_same_start_generating", len(generating), len(unchanged)),
        ("large_same_start_generating_small_unit", int((rows["has_generator"] & rows["installed_kw"].le(SMALL_KW)).sum()), len(generating)),
        ("large_same_start_generating_small_unit_maximum_kw",
         float(rows.loc[rows["installed_kw"].between(1, SMALL_KW), "installed_kw"].max()), len(generating)),
        ("large_same_start_generating_shared", int(rows["shared_output"].sum()), len(generating)),
        ("large_same_start_generating_larger_unit", int(rows["installed_kw"].gt(SMALL_KW).sum()), len(generating)),
    ]


def waste_totals(ends: Endpoints) -> list[tuple]:
    rows = []
    totals = {}
    for year, records in ((2005, ends.first), (2024, ends.last)):
        totals[year] = [records.loc[mask, "waste_t"].sum() / 1e6 for mask in (records["generates"], ~records["generates"])]
        rows += [(f"waste_at_generating_facilities_fy{year}_million_t", totals[year][0], np.nan),
                 (f"waste_at_other_facilities_fy{year}_million_t", totals[year][1], np.nan)]
    rows += [
        ("waste_at_generating_facilities_change_pct", 100 * (totals[2024][0] / totals[2005][0] - 1), np.nan),
        ("waste_at_other_facilities_change_pct", 100 * (totals[2024][1] / totals[2005][1] - 1), np.nan),
    ]
    return rows


def benchmark(ends: Endpoints) -> list[tuple]:
    """Apply the MWh/t of recent facilities in a size class to the older ones.

    Arithmetic only: the result depends on the chosen benchmark and says nothing
    about what is feasible at a given site.
    """
    edges = [0, 70, 100, 200, 300, np.inf]
    labels = ["Under 70", "70-99", "100-199", "200-299", "300 or more"]
    running = ends.last[ends.last["processes_waste"]].copy()
    running["size_class"] = pd.cut(running["capacity_t_day"], edges, right=False, labels=labels)
    recent = running[running["year_started"].ge(2010)]
    all_recent = recent.groupby("size_class", observed=True)[["output_mwh", "waste_t"]].sum()
    rows = [
        (f"recent_facilities_mwh_per_t_{label.lower().replace(' ', '_').replace('-', '_to_')}t",
         all_recent.loc[label, "output_mwh"] / all_recent.loc[label, "waste_t"], int(recent["size_class"].eq(label).sum()))
        for label in labels
    ]
    valid = recent[recent["generates_within_bounds"]]
    totals = valid.groupby("size_class", observed=True)[["output_mwh", "waste_t"]].sum()
    level = totals["output_mwh"] / totals["waste_t"]
    ratios = valid["output_mwh"] / valid["waste_t"]
    choices = {
        "main": level,
        "lower_quartile": ratios.groupby(valid["size_class"], observed=True).quantile(0.25),
        "upper_quartile": ratios.groupby(valid["size_class"], observed=True).quantile(0.75),
        "median": ratios.groupby(valid["size_class"], observed=True).median(),
    }
    for name, period in (("started_2010_to_2014", valid["year_started"].lt(2015)), ("started_from_2015", valid["year_started"].ge(2015))):
        part = valid[period].groupby("size_class", observed=True)[["output_mwh", "waste_t"]].sum()
        choices[name] = part["output_mwh"] / part["waste_t"]
    old = running[running["capacity_t_day"].ge(LARGE_T_DAY) & running["year_started"].lt(2000)]
    for name, values in choices.items():
        expected = old["waste_t"] * old["size_class"].astype(str).map(values.rename(index=str))
        for group, mask in (("generating", old["generates"]), ("not_generating", ~old["generates"])):
            gap = (expected[mask].sum() - old.loc[mask, "output_mwh"].sum()) / 1e6
            rows.append((f"benchmark_{name}_old_large_{group}_million_mwh", float(gap), int(mask.sum())))
    return rows


# --------------------------------------------------- 7. checks asked for in review
def size_mix(ends: Endpoints) -> list[tuple]:
    """Facility coverage in FY2024 if the three size classes had kept their FY2005 weights."""
    rows, tables = [], {}
    for year, records in ((2005, ends.first), (2024, ends.last)):
        known = records[records["capacity_t_day"].gt(0)]
        sizes = pd.cut(known["capacity_t_day"], [0, LARGE_T_DAY, 300, np.inf], right=False, labels=["under_100", "100_to_299", "300_or_more"])
        tables[year] = known.groupby(sizes, observed=False)["has_generator"].agg(["sum", "count"])
        rows += [(f"with_generator_{name}t_fy{year}", int(row["sum"]), int(row["count"])) for name, row in tables[year].iterrows()]
    first, last = tables[2005], tables[2024]
    weights = first["count"] / first["count"].sum()
    fixed = 100 * float((weights * (last["sum"] / last["count"] - first["sum"] / first["count"])).sum())
    total = 100 * float(last["sum"].sum() / last["count"].sum() - first["sum"].sum() / first["count"].sum())
    return [*rows, ("coverage_change_at_fy2005_size_mix_points", fixed, np.nan), ("coverage_change_records_with_capacity_points", total, np.nan)]


def coverage_references(ends: Endpoints) -> list[tuple]:
    """Turnover share of the change in facility coverage under three reference choices."""
    first, last = ends.first["has_generator"], ends.last["has_generator"]
    change = last.mean() - first.mean()
    weight_new, weight_gone = len(ends.appearing) / len(last), len(ends.disappearing) / len(first)
    stay = last[ends.both].mean() - first[ends.both].mean()

    def turnover(reference: float) -> float:
        arriving = weight_new * (last[ends.appearing].mean() - reference)
        leaving = weight_gone * (reference - first[ends.disappearing].mean())
        return 100 * (arriving + leaving) / change

    return [
        ("coverage_turnover_share_main_pct", 100 * (1 - stay / change), np.nan),
        ("coverage_turnover_share_first_year_reference_pct", turnover(first.mean()), np.nan),
        ("coverage_turnover_share_average_reference_pct", turnover((first.mean() + last.mean()) / 2), np.nan),
    ]


def continuing_electricity(ends: Endpoints) -> list[tuple]:
    same = ends.both[(ends.first.loc[ends.both, "asset_episode_id"].to_numpy() == ends.last.loc[ends.both, "asset_episode_id"].to_numpy())]
    rows = []
    for label, ids in (("both_years", ends.both), ("same_episode", same)):
        first, last = ends.first.loc[ids], ends.last.loc[ids]
        rows.append((f"waste_change_{label}_pct", 100 * (last["waste_t"].sum() / first["waste_t"].sum() - 1), len(ids)))
        for rule, name in (("generates", "all_records"), ("generates_within_bounds", "within_bounds")):
            old, new = first[first[rule]], last[last[rule]]
            level = [part["output_mwh"].sum() / part["waste_t"].sum() for part in (old, new)]
            rows += [
                (f"generation_change_{label}_{name}_pct", 100 * (new["output_mwh"].sum() / old["output_mwh"].sum() - 1), len(ids)),
                (f"waste_with_generation_change_{label}_{name}_pct", 100 * (new["waste_t"].sum() / old["waste_t"].sum() - 1), len(ids)),
                (f"mwh_per_t_{label}_{name}_fy2005", level[0], len(old)),
                (f"mwh_per_t_{label}_{name}_fy2024", level[1], len(new)),
                (f"mwh_per_t_change_{label}_{name}_pct", 100 * (level[1] / level[0] - 1), np.nan),
                (f"generator_size_change_{label}_{name}_pct", 100 * (
                    (new["installed_kw"].sum() / new["capacity_t_day"].sum()) / (old["installed_kw"].sum() / old["capacity_t_day"].sum()) - 1), np.nan),
            ]
    return rows


def heating_values(ends: Endpoints) -> list[tuple]:
    """Waste-weighted heating value behind the national rise, calculated and measured."""
    split = pd.read_csv(OUT / "national_link_split.csv").set_index(["sample", "quantity"])
    rise = np.log(float(split.loc[("Records within bounds", "mwh_per_t_all_waste"), "ratio"]))
    rows = []
    for name in ("calculated", "measured"):
        level = {}
        for year, records in ((2005, ends.first), (2024, ends.last)):
            valid = records[records["generates_within_bounds"]]
            value = valid["heating_value_kj_kg"] / 1000 if name == "calculated" else valid["measured_mj_kg"]
            known = value.between(HEATING_VALUE_FLOOR_MJ_KG, HEATING_VALUE_CEIL_MJ_KG)
            level[year] = float(np.average(value[known], weights=valid.loc[known, "waste_t"]))
            rows.append((f"heating_value_{name}_fy{year}_mj_kg", level[year], int(known.sum())))
        ratio = level[2024] / level[2005]
        rows += [(f"heating_value_{name}_change_pct", 100 * (ratio - 1), np.nan),
                 (f"heating_value_{name}_share_of_national_rise_pct", 100 * float(np.log(ratio) / rise), np.nan)]
    return rows


def main_text_references(ends: Endpoints) -> list[tuple]:
    """Two references in the main text: the usual generator of a new facility, and what the two rebuild rules find."""
    last = ends.last
    similar = last[last["processes_waste"] & last["capacity_t_day"].between(LARGE_T_DAY, 120) & last["year_started"].ge(2010)]
    first, now = ends.first.loc[ends.both], last.loc[ends.both]
    changed = first["asset_episode_id"].to_numpy() != now["asset_episode_id"].to_numpy()
    shift = now["year_started"] - first["year_started"]
    if shift[~changed].ge(5).any():
        raise ValueError("A facility counts as rebuilt without a new asset episode")
    return [
        ("started_2010_100_to_120t_median_generator_kw", float(similar["installed_kw"].median()), len(similar)),
        ("changed_episode_start_year_five_or_more_later", int(shift[changed].ge(5).sum()), int(changed.sum())),
        ("changed_episode_start_year_three_or_four_later", int(shift[changed].between(3, 4).sum()), int(changed.sum())),
    ]


def one_furnace_capacities(frame: pd.DataFrame, ends: Endpoints) -> list[tuple]:
    """FY2005 capacities whose next changed report is the old value times the furnaces."""
    corrected = ends.first["capacity_t_day"].copy()
    for lineage, history in frame[frame["stable_site_id"].isin(ends.first.index)].groupby("stable_site_id"):
        first = history[history["fiscal_year"].eq(2005)].iloc[0]
        old, furnaces = first["capacity_t_day"], first["n_furnaces"]
        if not (old > 0 and furnaces >= 2):
            continue
        later = history[history["fiscal_year"].gt(2005) & history["capacity_t_day"].gt(0) & history["capacity_t_day"].ne(old)].head(1)
        if len(later) and later["n_furnaces"].iloc[0] == furnaces and later["year_started"].iloc[0] == first["year_started"] \
                and np.isclose(later["capacity_t_day"].iloc[0], old * furnaces, rtol=0.01):
            corrected[lineage] = old * furnaces
    changed = corrected.ne(ends.first["capacity_t_day"]) & corrected.notna()
    known = corrected[corrected.gt(0)]
    return [
        ("one_furnace_capacity_fy2005", int(changed.sum()), len(ends.first)),
        ("one_furnace_capacity_fy2005_with_generator", int((changed & ends.first["has_generator"]).sum()), int(changed.sum())),
        ("share_100t_or_more_fy2005_corrected_pct", 100 * float(known.ge(LARGE_T_DAY).mean()), len(known)),
    ]


def write_report(by_year: pd.DataFrame, gains: pd.DataFrame, counts: pd.DataFrame) -> None:
    classes = gains.groupby("class").agg(
        lineages=("class", "size"), minimum_kw=("event_kw", "min"), median_kw=("event_kw", "median"), maximum_kw=("event_kw", "max")
    ).reset_index()
    lines = [
        "# Checks With The Facility-Change Field",
        "",
        "Generated by `code/analysis/12_facility_change_checks.py`. Descriptive only.",
        "",
        "The field is the owner's own report in the annual survey. It is not used in the record linkage, but",
        "it comes from the same survey as every other field. It supports a reading of the turnover and does",
        "not verify any opening or closure. Closures are not marked before FY2007, and newly operating",
        "facilities are marked separately only from FY2009.",
        "",
        "## Reports by fiscal year",
        "",
        "The last column leaves out records reported as closed, facilities set up by a prefecture, and empty",
        "rows left by a transfer. It equals the Ministry's published number of facilities from FY2015 on.",
        "",
        by_year.to_markdown(index=False),
        "",
        "## Lineages that first reported a generator after a record without one",
        "",
        classes.to_markdown(index=False, floatfmt=".0f"),
        "",
        "## Counts used in the thesis",
        "",
        counts.to_markdown(index=False, floatfmt=".3f"),
    ]
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    frame = attach_change_field(load_panel())
    field = frame[["source_record_id", "stable_site_id", "fiscal_year", "facility_change"]]
    field.to_csv(FIELD_CSV, index=False, encoding="utf-8")
    frame = prepare(frame)
    ends = Endpoints(frame)
    by_year = reports_by_year(frame)
    gains = generator_gains(frame, ends)
    kinds = gains["class"].value_counts()
    rows = [
        *lineage_reports(frame, ends),
        *link_free_counts(frame),
        *((f"first_generator_{name}", int(kinds[label]), len(gains)) for name, label in (
            ("rebuilt", "Rebuilt (start year moved three years or more)"),
            ("new_plant", "New plant recorded before its generator"),
            ("small_unit", f"Unit of {SMALL_KW} kW or less, no reported rebuild"),
            ("larger_unit", "Larger unit, no reported rebuild"),
        )),
        *endpoint_gain_counts(ends),
        *active_split(frame, ends),
        *replacement_counts(frame),
        *ministry_reconciliation(frame, ends, by_year),
        *large_facility_fates(frame, ends),
        *waste_totals(ends),
        *benchmark(ends),
        *size_mix(ends),
        *coverage_references(ends),
        *continuing_electricity(ends),
        *heating_values(ends),
        *one_furnace_capacities(frame, ends),
        *main_text_references(ends),
    ]
    counts = pd.DataFrame(rows, columns=["measure", "value", "of"])
    if counts["measure"].duplicated().any():
        raise ValueError("A measure is reported twice")
    by_year.to_csv(BY_YEAR_CSV, index=False)
    gains.to_csv(GAINS_CSV, index=False, float_format="%.10g")
    counts.to_csv(COUNTS_CSV, index=False, float_format="%.10g")
    write_report(by_year, gains, counts)
    write_stage_manifest(
        "12_facility_change_checks",
        inputs=["data/raw/facility_annual", "data/processed/incineration_panel.csv", "data/processed/incineration_panel_identified.csv", "output/national_link_split.csv"],
        outputs=[str(path.relative_to(REPO_ROOT)) for path in (FIELD_CSV, BY_YEAR_CSV, COUNTS_CSV, GAINS_CSV, REPORT_MD)],
        metadata={"records": int(len(frame)), "records_with_a_report": int(frame["facility_change"].ne("").sum())},
    )
    print(f"Wrote {BY_YEAR_CSV.name}, {COUNTS_CSV.name}, {GAINS_CSV.name}, {REPORT_MD.name} and {FIELD_CSV.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
