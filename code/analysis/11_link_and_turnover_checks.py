#!/usr/bin/env python3
"""Three analyses that connect the two questions of the graduation thesis.

1. National split. Gross electricity per tonne of all recorded waste equals
   throughput coverage times gross MWh/t at generating facilities, and the
   second term equals 0.024 x generator size x capacity factor / utilization
   when each ratio is taken over the summed quantities. The change between the
   first and last year therefore splits exactly into four factors. The change
   in the total, in coverage, and in generator size is also split into lineages
   observed in both years, appearing records, and disappearing records, with
   the Melitz-Polanec method that 05_fleet_decomposition.py uses for facility
   coverage.
2. Start-year evidence on appearing and disappearing records. How many lineages
   observed only in the last year report a start year inside the study period,
   and how many lineages observed only in the first year had stopped processing
   waste by their last record. Each count is set beside a baseline.
3. Generation by facility size and reported start year among records with
   waste throughput, and where the waste without generation is processed.

The analyses are descriptive. Lineages are administrative links, and the
reported start year is itself one of the linking fields, so part 2 supports the
turnover reading but does not verify a physical opening or closure.

4. Checks on the readings: other end years for the split, continuing facilities
   that gained or lost a generator, new facilities in their first operating
   record, small facilities above and below 70 t/day, records with impossible
   output, and pairs of appearing and disappearing lineages that look like
   missed links. The last check changes no link; it only shows how the coverage
   split would move.

Outputs: output/national_link_split.csv, output/national_turnover_split.csv,
output/national_split_windows.csv, output/link_and_turnover_counts.csv,
output/turnover_start_year_evidence.csv,
output/generation_by_size_and_start_year.csv and
output/link_and_turnover_checks.md.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

from panel_utils import (
    CAPACITY_FACTOR_CEIL,
    CAPACITY_FACTOR_FLOOR,
    EFF_CEIL,
    EFF_FLOOR,
    OUTPUT_DIR,
    load_panel,
)

OUT = Path(OUTPUT_DIR)
SPLIT_CSV = OUT / "national_link_split.csv"
TURNOVER_SPLIT_CSV = OUT / "national_turnover_split.csv"
WINDOWS_CSV = OUT / "national_split_windows.csv"
COUNTS_CSV = OUT / "link_and_turnover_counts.csv"
TURNOVER_CSV = OUT / "turnover_start_year_evidence.csv"
GENERATION_CSV = OUT / "generation_by_size_and_start_year.csv"
REPORT_MD = OUT / "link_and_turnover_checks.md"

FIRST_YEAR, LAST_YEAR = 2005, 2024
MINIMUM_T_DAY = 100  # the minimum scale in the 1997 consolidation notice
TARGET_T_DAY = 300  # the target scale in the same notice
COHORT_EDGES = [-np.inf, 1989, 1999, 2009, np.inf]
COHORTS = ["Before 1990", "1990-1999", "2000-2009", "2010 or later"]
FACTORS = ["throughput_coverage", "generator_size", "capacity_factor", "utilization_inverse"]


def prepare(panel: pd.DataFrame) -> pd.DataFrame:
    frame = panel.copy()
    frame["waste_t"] = frame["throughput_t_year"].fillna(0)
    frame["output_mwh"] = frame["power_generated_mwh"].fillna(0)
    frame["installed_kw"] = frame["power_capacity_kw"].fillna(0)
    frame["has_generator"] = frame["installed_kw"].gt(0)
    frame["processes_waste"] = frame["waste_t"].gt(0)
    frame["generates"] = frame["processes_waste"] & frame["output_mwh"].gt(0)
    gross = frame["output_mwh"] / frame["waste_t"].where(frame["processes_waste"])
    factor = frame["output_mwh"] / (8.76 * frame["installed_kw"].where(frame["has_generator"]))
    # Same rule as engineering_output_valid in 05_fleet_decomposition.py.
    frame["generates_within_bounds"] = (
        frame["generates"]
        & frame["has_generator"]
        & gross.between(EFF_FLOOR, EFF_CEIL)
        & factor.between(CAPACITY_FACTOR_FLOOR, CAPACITY_FACTOR_CEIL)
    )
    frame["start_group"] = pd.cut(frame["year_started"], COHORT_EDGES, labels=COHORTS)
    return frame


# ------------------------------------------------------------- 1. national split
def national_levels(frame: pd.DataFrame, rule: str, year: int | tuple[int, ...]) -> dict[str, float]:
    years = (year,) if isinstance(year, int) else year
    records = frame[frame["fiscal_year"].isin(years)]
    generating = records[records[rule]]
    total_waste = float(records["waste_t"].sum())
    waste, output = float(generating["waste_t"].sum()), float(generating["output_mwh"].sum())
    installed, capacity = float(generating["installed_kw"].sum()), float(generating["capacity_t_day"].sum())
    utilization = waste / (365 * capacity)
    levels = {
        "records": len(generating),
        "gross_generation_gwh": output / 1e3,
        "mean_generator_kw": installed / len(generating),
        "mean_facility_t_day": capacity / len(generating),
        "total_waste_million_t": total_waste / 1e6,
        "mwh_per_t_all_waste": output / total_waste,
        "throughput_coverage": waste / total_waste,
        "mwh_per_t_generating": output / waste,
        "generator_size": installed / capacity,
        "capacity_factor": output / (8.76 * installed),
        "utilization": utilization,
        "utilization_inverse": 1 / utilization,
    }
    product = 0.024 * np.prod([levels[name] for name in FACTORS])
    if abs(product - levels["mwh_per_t_all_waste"]) > 1e-12:
        raise ValueError(f"National identity fails for {rule} in FY{year}: {product}")
    return levels


def national_split(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for sample, rule in (
        ("Records within bounds", "generates_within_bounds"),
        ("All records with output", "generates"),
    ):
        first, last = (national_levels(frame, rule, year) for year in (FIRST_YEAR, LAST_YEAR))
        total_log = np.log(last["mwh_per_t_all_waste"] / first["mwh_per_t_all_waste"])
        for quantity in first:
            ratio = last[quantity] / first[quantity]
            rows.append(
                {
                    "sample": sample,
                    "quantity": quantity,
                    f"fy{FIRST_YEAR}": first[quantity],
                    f"fy{LAST_YEAR}": last[quantity],
                    "ratio": ratio,
                    "share_of_log_change_pct": (
                        100 * np.log(ratio) / total_log
                        if quantity in (*FACTORS, "mwh_per_t_generating", "mwh_per_t_all_waste")
                        else np.nan
                    ),
                }
            )
    result = pd.DataFrame(rows)
    parts = result[result["quantity"].isin(FACTORS)].groupby("sample")["share_of_log_change_pct"].sum()
    if not np.allclose(parts, 100):
        raise ValueError(f"The four factors do not sum to the change: {parts.to_dict()}")
    stage = pd.read_csv(OUT / "fleet_decomposition.csv").set_index("fiscal_year")
    primary = result[result["sample"].eq("Records within bounds")].set_index("quantity")
    for year in (FIRST_YEAR, LAST_YEAR):
        if not np.isclose(primary.loc["mwh_per_t_all_waste", f"fy{year}"], stage.loc[year, "fleet_valid_gross_mwh_t"]):
            raise ValueError(f"FY{year} differs from output/fleet_decomposition.csv")
    return result


def turnover_split(frame: pd.DataFrame) -> pd.DataFrame:
    """Split the change in each weighted ratio by endpoint group (Melitz & Polanec, 2015)."""
    first, last = (frame[frame["fiscal_year"].eq(year)] for year in (FIRST_YEAR, LAST_YEAR))
    both = set(first["stable_site_id"]) & set(last["stable_site_id"])
    rule = "generates_within_bounds"
    rows = []
    for quantity, numerator, denominator, only_generating in (
        ("mwh_per_t_all_waste", "output_mwh", "waste_t", False),
        ("throughput_coverage", "waste_t", "waste_t", False),
        ("generator_size", "installed_kw", "capacity_t_day", True),
    ):
        def parts(records: pd.DataFrame) -> dict[str, float]:
            records = records[records[rule]] if only_generating else records
            top = records[numerator].where(records[rule], 0.0)
            bottom = records[denominator]
            stays = records["stable_site_id"].isin(both)
            return {
                "all": top.sum() / bottom.sum(),
                "stay": top[stays].sum() / bottom[stays].sum(),
                "other": top[~stays].sum() / bottom[~stays].sum(),
                "other_weight": bottom[~stays].sum() / bottom.sum(),
            }

        old, new = parts(first), parts(last)
        change = new["all"] - old["all"]
        continuing = new["stay"] - old["stay"]
        appearing = new["other_weight"] * (new["other"] - new["stay"])
        disappearing = old["other_weight"] * (old["stay"] - old["other"])
        if not np.isclose(continuing + appearing + disappearing, change, rtol=0, atol=1e-12):
            raise ValueError(f"The endpoint groups do not sum to the change in {quantity}")
        # The same change under two other published reference points: the first
        # year's ratio (Foster, Haltiwanger & Krizan) and the mean of both years
        # (Griliches & Regev). Appearing minus disappearing records.
        def share_against(reference: float) -> float:
            return 100 * (
                new["other_weight"] * (new["other"] - reference)
                - old["other_weight"] * (old["other"] - reference)
            ) / change
        rows.append(
            {
                "quantity": quantity,
                "change": change,
                "both_years_fy2005": old["stay"],
                "both_years_fy2024": new["stay"],
                "fy2005_only": old["other"],
                "fy2024_only": new["other"],
                "both_years_part": continuing,
                "appearing_part": appearing,
                "disappearing_part": disappearing,
                "turnover_share_pct": 100 * (appearing + disappearing) / change,
                "turnover_share_first_year_reference_pct": share_against(old["all"]),
                "turnover_share_average_reference_pct": share_against((old["all"] + new["all"]) / 2),
            }
        )
    return pd.DataFrame(rows)


def continuing_split(frame: pd.DataFrame) -> pd.DataFrame:
    """Apply the four-factor split to the lineages observed in both years."""
    ends = frame[frame["fiscal_year"].isin((FIRST_YEAR, LAST_YEAR))]
    years = ends.groupby("stable_site_id")["fiscal_year"].transform("nunique")
    first, last = (national_levels(ends[years.eq(2)], "generates_within_bounds", year) for year in (FIRST_YEAR, LAST_YEAR))
    total_log = np.log(last["mwh_per_t_all_waste"] / first["mwh_per_t_all_waste"])
    return pd.DataFrame(
        [
            {
                "sample": "Lineages in both years, records within bounds",
                "quantity": quantity,
                f"fy{FIRST_YEAR}": first[quantity],
                f"fy{LAST_YEAR}": last[quantity],
                "ratio": last[quantity] / first[quantity],
                "share_of_log_change_pct": (
                    100 * np.log(last[quantity] / first[quantity]) / total_log
                    if quantity in (*FACTORS, "mwh_per_t_generating", "mwh_per_t_all_waste")
                    else np.nan
                ),
            }
            for quantity in first
        ]
    )


# --------------------------------------------------------- 2. start-year evidence
def turnover_evidence(frame: pd.DataFrame) -> pd.DataFrame:
    first = frame[frame["fiscal_year"].eq(FIRST_YEAR)].set_index("stable_site_id")
    last = frame[frame["fiscal_year"].eq(LAST_YEAR)].set_index("stable_site_id")
    both = first.index.intersection(last.index)
    appearing = last.loc[last.index.difference(first.index)]
    leaving = first.index.difference(last.index)
    final = frame.sort_values("fiscal_year").groupby("stable_site_id").tail(1).set_index("stable_site_id").loc[leaving]
    earlier = frame[frame["fiscal_year"].lt(LAST_YEAR) & frame["stable_site_id"].isin(both)]
    inside = lambda group: group["year_started"].ge(FIRST_YEAR)  # noqa: E731
    with_generator = appearing[appearing["has_generator"]]
    rows = [
        ("Appearing lineages with a start year of 2005 or later", int(inside(appearing).sum()), len(appearing)),
        ("Appearing lineages with a generator and a start year of 2005 or later", int(inside(with_generator).sum()), len(with_generator)),
        ("Baseline: lineages in both years with a start year of 2005 or later", int(inside(last.loc[both]).sum()), len(both)),
        ("Disappearing lineages with no throughput in their last record", int((~final["processes_waste"]).sum()), len(final)),
        ("Baseline: FY2005-FY2023 records of lineages in both years with no throughput", int((~earlier["processes_waste"]).sum()), len(earlier)),
    ]
    result = pd.DataFrame(rows, columns=["measure", "count", "total"])
    result["share_pct"] = 100 * result["count"] / result["total"]
    return result


# ------------------------------------------------- 3. generation by size and start
def generation_by_size_and_start(frame: pd.DataFrame) -> pd.DataFrame:
    active = frame[frame["processes_waste"]].copy()
    active["size_group"] = np.where(active["capacity_t_day"].ge(MINIMUM_T_DAY), "100 t/day or more", "Under 100 t/day")
    rows = []
    for year in (FIRST_YEAR, LAST_YEAR):
        records = active[active["fiscal_year"].eq(year)]
        if records[["capacity_t_day", "start_group"]].isna().any().any() and year == LAST_YEAR:
            raise ValueError(f"FY{year} has active records without a size or start year")
        total_waste = records["waste_t"].sum()
        without = records.loc[~records["generates"], "waste_t"].sum()
        for size in ("Under 100 t/day", "100 t/day or more"):
            for start in COHORTS:
                cell = records[records["size_group"].eq(size) & records["start_group"].eq(start)]
                idle = cell.loc[~cell["generates"], "waste_t"].sum()
                rows.append(
                    {
                        "fiscal_year": year,
                        "size_group": size,
                        "start_year_group": start,
                        "records": len(cell),
                        "generating": int(cell["generates"].sum()),
                        "generating_pct": 100 * cell["generates"].mean() if len(cell) else np.nan,
                        "not_generating": int((~cell["generates"]).sum()),
                        "waste_without_generation_t": idle,
                        "share_of_all_waste_pct": 100 * idle / total_waste,
                        "share_of_waste_without_generation_pct": 100 * idle / without,
                    }
                )
    return pd.DataFrame(rows)


# --------------------------------------------------------------- 4. further checks
def split_windows(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    windows = [((year,), (LAST_YEAR,)) for year in range(FIRST_YEAR, 2011)] + [((2005, 2006, 2007), (2022, 2023, 2024))]
    for start, end in windows:
        first, last = (national_levels(frame, "generates_within_bounds", years) for years in (start, end))
        total_log = np.log(last["mwh_per_t_all_waste"] / first["mwh_per_t_all_waste"])
        rows.append(
            {
                "start": "-".join(map(str, (start[0], start[-1]))) if len(start) > 1 else str(start[0]),
                "end": "-".join(map(str, (end[0], end[-1]))) if len(end) > 1 else str(end[0]),
                "ratio": last["mwh_per_t_all_waste"] / first["mwh_per_t_all_waste"],
                **{f"{name}_share_pct": 100 * np.log(last[name] / first[name]) / total_log for name in FACTORS},
            }
        )
    return pd.DataFrame(rows)


def possible_missed_links(frame: pd.DataFrame, start_year_shift: int = 0) -> pd.DataFrame:
    """Pair appearing with disappearing lineages that agree on stable characteristics.

    Same prefecture, start year and furnace count, processing capacity within
    2%, and a first record one to four years after the other lineage's last.
    """
    first_ids = set(frame.loc[frame["fiscal_year"].eq(FIRST_YEAR), "stable_site_id"])
    last_ids = set(frame.loc[frame["fiscal_year"].eq(LAST_YEAR), "stable_site_id"])
    columns = ["stable_site_id", "fiscal_year", "prefecture", "muni_code", "year_started", "n_furnaces", "capacity_t_day"]
    ordered = frame.sort_values("fiscal_year")
    opening = ordered.groupby("stable_site_id").head(1).loc[lambda x: x["stable_site_id"].isin(last_ids - first_ids), columns]
    closing = ordered.groupby("stable_site_id").tail(1).loc[lambda x: x["stable_site_id"].isin(first_ids - last_ids), columns]
    closing = closing.assign(year_started=closing["year_started"] + start_year_shift)
    pairs = opening.merge(closing, on=["prefecture", "year_started", "n_furnaces"], suffixes=("", "_before"))
    pairs = pairs[
        (pairs["fiscal_year"] - pairs["fiscal_year_before"]).between(1, 4)
        & (pairs["capacity_t_day"] / pairs["capacity_t_day_before"] - 1).abs().le(0.02)
    ]
    if start_year_shift == 0 and (pairs["stable_site_id"].duplicated().any() or pairs["stable_site_id_before"].duplicated().any()):
        raise ValueError("Possible missed links are not one to one")
    return pairs


def facility_coverage_parts(first: pd.DataFrame, last: pd.DataFrame) -> dict[str, float]:
    stay_first, stay_last = first["stable_site_id"].isin(last["stable_site_id"]), last["stable_site_id"].isin(first["stable_site_id"])
    share = lambda rows: 100 * rows["has_generator"].mean()  # noqa: E731
    return {
        "both": int(stay_first.sum()),
        "appearing": int((~stay_last).sum()),
        "disappearing": int((~stay_first).sum()),
        "both_points": share(last[stay_last]) - share(first[stay_first]),
        "appearing_points": (~stay_last).mean() * (share(last[~stay_last]) - share(last[stay_last])),
        "disappearing_points": (~stay_first).mean() * (share(first[stay_first]) - share(first[~stay_first])),
    }


def first_operating_records(frame: pd.DataFrame) -> pd.DataFrame:
    """First record with waste throughput of each asset episode at 100 t/day or more.

    An asset episode is one lineage under one reported start year, so a facility
    rebuilt inside a lineage counts again. Kept are episodes with a start year of
    2005 or later whose first operating record lies within one year of it. The
    start year is a calendar year, so a facility opened in January to March first
    appears one fiscal year earlier. A later first record could miss a generator
    added in between.
    """
    active = frame[frame["processes_waste"] & frame["capacity_t_day"].ge(MINIMUM_T_DAY) & frame["year_started"].ge(FIRST_YEAR)]
    first = active.sort_values("fiscal_year").drop_duplicates("asset_episode_id")
    return first[(first["fiscal_year"] - first["year_started"]).between(-1, 1)]


def same_municipality_scenario(first: pd.DataFrame, last: pd.DataFrame) -> dict[str, str]:
    """Pair each appearing lineage with a disappearing one in the same municipality.

    An upper scenario, not a set of links: it treats every pair as one rebuilt
    site. Pairs are one to one and minimize the total difference in capacity.
    """
    appearing, left = last.loc[last.index.difference(first.index)], first.loc[first.index.difference(last.index)]
    names: dict[str, str] = {}
    for code, new in appearing.groupby("muni_code"):
        old = left[left["muni_code"].eq(code)]
        if old.empty:
            continue
        gap = np.abs(np.subtract.outer(np.log(new["capacity_t_day"].clip(lower=1).fillna(1).to_numpy()),
                                       np.log(old["capacity_t_day"].clip(lower=1).fillna(1).to_numpy())))
        for i, j in zip(*linear_sum_assignment(gap)):
            names[new.index[i]] = old.index[j]
    return names


def further_counts(frame: pd.DataFrame) -> pd.DataFrame:
    first, last = (frame[frame["fiscal_year"].eq(year)].set_index("stable_site_id") for year in (FIRST_YEAR, LAST_YEAR))
    both = first.index.intersection(last.index)
    before, after = first.loc[both], last.loc[both]
    idle = before["capacity_t_day"].ge(MINIMUM_T_DAY) & before["processes_waste"] & ~before["generates"] & after["processes_waste"]
    later = (after["year_started"] - before["year_started"]).ge(5)
    active = last[last["processes_waste"]]
    new = active[active["year_started"].ge(2010)]
    middle, small = new[new["capacity_t_day"].between(70, MINIMUM_T_DAY, inclusive="left")], new[new["capacity_t_day"].lt(70)]
    old = active[active["capacity_t_day"].ge(MINIMUM_T_DAY) & active["year_started"].lt(2000) & ~active["generates"]]
    other = last.loc[last.index.difference(first.index)].loc[lambda x: x["year_started"].lt(FIRST_YEAR)]
    gained, lost = ~before["has_generator"] & after["has_generator"], before["has_generator"] & ~after["has_generator"]
    appearing_generators = last.loc[last.index.difference(first.index)].loc[lambda x: x["has_generator"]]
    left_codes = set(first.loc[first.index.difference(last.index), "muni_code"])
    opened = first_operating_records(frame)
    large = active[active["capacity_t_day"].ge(TARGET_T_DAY) & active["year_started"].ge(1990)]
    generators = last[last["has_generator"]]
    # Output more than ten times what the installed generator could produce in a year.
    impossible = frame[frame["has_generator"] & frame["output_mwh"].gt(10 * 8.76 * frame["installed_kw"])]
    # The step from the bounds of Table 9 to every check of the RQ2 sample.
    bounded = first[first["generates_within_bounds"]]
    utilization = bounded["waste_t"] / (365 * bounded["capacity_t_day"])
    late_start, over_used = bounded["year_started"].gt(FIRST_YEAR), utilization.gt(1.20)
    pairs = possible_missed_links(frame)
    placebo = max(len(possible_missed_links(frame, shift)) for shift in (-3, -2, 2, 3))
    names = dict(zip(pairs["stable_site_id"], pairs["stable_site_id_before"]))
    joined = last.reset_index()
    joined["stable_site_id"] = joined["stable_site_id"].replace(names)
    parts = facility_coverage_parts(first.reset_index(), joined)
    rebuilt = same_municipality_scenario(first, last)
    scenario = last.reset_index()
    scenario["stable_site_id"] = scenario["stable_site_id"].replace(rebuilt)
    scenario_parts = facility_coverage_parts(first.reset_index(), scenario)
    ordered = frame.sort_values("fiscal_year").groupby("stable_site_id")["has_generator"]
    without = ~ordered.first()
    fy2008 = frame[frame["fiscal_year"].eq(2008)]
    rows = [
        ("continuing_100t_generate_later", int((idle & after["generates"]).sum()), int(idle.sum())),
        ("continuing_100t_generate_later_with_later_start_year", int((idle & after["generates"] & later).sum()), int((idle & after["generates"]).sum())),
        ("continuing_100t_generate_later_without_later_start_year", int((idle & after["generates"] & ~later).sum()), int((idle & ~later).sum())),
        ("lineages_first_without_generator_later_with", int((without & ordered.any()).sum()), int(without.sum())),
        ("started_2010_70_to_99t_generating", int(middle["generates"].sum()), len(middle)),
        ("started_2010_under_70t_generating", int(small["generates"].sum()), len(small)),
        ("old_100t_not_generating_under_200t", int(old["capacity_t_day"].lt(200).sum()), len(old)),
        ("possible_missed_links_of_earlier_start_years", int(pairs["stable_site_id"].isin(other.index).sum()), len(other)),
        ("possible_missed_links_municipality_code_changed", int(pairs["muni_code"].ne(pairs["muni_code_before"]).sum()), len(pairs)),
        ("possible_missed_links_placebo_maximum", placebo, len(pairs)),
        *((f"rejoined_{name}", value, np.nan) for name, value in parts.items()),
        ("same_municipality_scenario_pairs", len(rebuilt), len(last.index.difference(first.index))),
        ("same_municipality_scenario_both_points", scenario_parts["both_points"], np.nan),
        ("continuing_gained_generator", int(gained.sum()), len(both)),
        ("continuing_gained_generator_with_later_start_year", int((gained & later).sum()), int(gained.sum())),
        ("continuing_lost_generator", int(lost.sum()), len(both)),
        ("continuing_lost_generator_idle_in_last_year", int((lost & ~after["processes_waste"]).sum()), int(lost.sum())),
        ("appearing_generators_municipality_code_disappeared", int(appearing_generators["muni_code"].isin(left_codes).sum()), len(appearing_generators)),
        ("first_operating_record_with_generator", int(opened["has_generator"].sum()), len(opened)),
        ("started_1990_300t_generating", int(large["generates"].sum()), len(large)),
        ("generators_1950_to_1999_kw", int(generators["installed_kw"].between(1950, 2000, inclusive="left").sum()), len(generators)),
        ("impossible_output_records", len(impossible), len(frame)),
        *((f"impossible_output_records_fy{year}", int(count), len(impossible)) for year, count in impossible["fiscal_year"].value_counts().sort_index().items()),
        ("fy2008_generation_gwh_all_entries", float(fy2008["output_mwh"].sum() / 1000), np.nan),
        ("fy2008_generation_gwh_possible_entries", float(fy2008["output_mwh"].drop(impossible.index, errors="ignore").sum() / 1000), np.nan),
        ("fy2005_bounded_records_start_after_year", int(late_start.sum()), len(bounded)),
        ("fy2005_bounded_records_utilization_above_bound", int((over_used & ~late_start).sum()), len(bounded)),
    ]
    return pd.DataFrame(rows, columns=["measure", "value", "of"])


def write_report(split: pd.DataFrame, by_group: pd.DataFrame, windows: pd.DataFrame, counts: pd.DataFrame, turnover: pd.DataFrame, generation: pd.DataFrame) -> None:
    large_old = generation[
        generation["fiscal_year"].eq(LAST_YEAR)
        & generation["size_group"].eq("100 t/day or more")
        & generation["start_year_group"].isin(COHORTS[:2])
    ]
    lines = [
        "# Links Between The Two Thesis Questions",
        "",
        "Generated by `code/analysis/11_link_and_turnover_checks.py`. Descriptive only.",
        "",
        "## 1. Gross electricity per tonne of all recorded waste",
        "",
        "MWh per tonne of all waste = throughput coverage x 0.024 x generator size x capacity factor / utilization.",
        "Each ratio is taken over quantities summed across the generating records of the year.",
        "",
        split.to_markdown(index=False, floatfmt=".4f"),
        "",
        "Changes split by endpoint group (Melitz-Polanec), for generating records within bounds:",
        "",
        by_group.to_markdown(index=False, floatfmt=".4f"),
        "",
        "## 2. Start-year evidence on appearing and disappearing records",
        "",
        "The reported start year is one of the linking fields. A facility rebuilt under a new start",
        "year can therefore count as an appearing lineage, and none of these counts verifies a",
        "physical opening or closure.",
        "",
        turnover.to_markdown(index=False, floatfmt=".1f"),
        "",
        "## 3. Generation by facility size and reported start year",
        "",
        generation.to_markdown(index=False, floatfmt=".1f"),
        "",
        (
            f"In FY{LAST_YEAR}, {int(large_old['not_generating'].sum())} records at {MINIMUM_T_DAY} t/day or more with a start "
            f"year before 2000 processed {large_old['waste_without_generation_t'].sum() / 1e6:.2f} million tonnes without "
            f"generating, {large_old['share_of_waste_without_generation_pct'].sum():.1f}% of all waste processed without "
            f"generation and {large_old['share_of_all_waste_pct'].sum():.1f}% of all recorded waste. This locates the "
            "waste and does not show that generation is feasible there."
        ),
        "",
        "## 4. Checks on the readings",
        "",
        "The national split between other end years (shares of the rise, in percent):",
        "",
        windows.to_markdown(index=False, floatfmt=".2f"),
        "",
        "Supporting counts. Possible missed links agree on prefecture, start year and furnace count, have",
        "processing capacity within 2%, and are one to four years apart. They have not been reviewed and are",
        "not used in any other result.",
        "",
        counts.to_markdown(index=False, floatfmt=".2f"),
    ]
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    frame = prepare(load_panel())
    split = pd.concat([national_split(frame), continuing_split(frame)], ignore_index=True)
    by_group = turnover_split(frame)
    turnover, generation = turnover_evidence(frame), generation_by_size_and_start(frame)
    split.to_csv(SPLIT_CSV, index=False, float_format="%.10g")
    by_group.to_csv(TURNOVER_SPLIT_CSV, index=False, float_format="%.10g")
    turnover.to_csv(TURNOVER_CSV, index=False, float_format="%.10g")
    generation.to_csv(GENERATION_CSV, index=False, float_format="%.10g")
    windows, counts = split_windows(frame), further_counts(frame)
    windows.to_csv(WINDOWS_CSV, index=False, float_format="%.10g")
    counts.to_csv(COUNTS_CSV, index=False, float_format="%.10g")
    write_report(split, by_group, windows, counts, turnover, generation)
    print(f"Wrote {SPLIT_CSV.name}, {TURNOVER_SPLIT_CSV.name}, {WINDOWS_CSV.name}, {COUNTS_CSV.name}, {TURNOVER_CSV.name}, {GENERATION_CSV.name}, {REPORT_MD.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
