#!/usr/bin/env python3
"""Checks raised in the December 2026 full reads of the thesis.

1. Cohort gaps under each robustness check. Appendix B.3 says the component
   conclusions are stable but shows one example coefficient. This table gives
   the three cohort gaps in log gross MWh/t, and the generator-size part of
   each, under every check.
2. Processing capacity (t/day) of the lineages observed only in FY2005, only
   in FY2024, and in both years.
3. A thermal check. Gross MWh/t equals a gross thermal conversion ratio times
   the reported lower heating value (divided by 3.6), so the cohort gap in log
   gross MWh/t splits exactly into a conversion-ratio part and a heating-value
   part on the records that report a plausible heating value.
4. Start-year records. An annual ratio assumes a full year of operation, but a
   facility's first year is often partial. The capacity-factor differences are
   compared with and without records from the reported start year, with the
   counts that show why this matters most for the newest cohort.

No canonical stage or sample definition is changed. The script reuses the
shared control design (05_panel_regression.common_design) and the bound sets
and estimator of 06_robustness.

Outputs: output/review_cohort_gap_robustness.csv,
output/review_endpoint_group_sizes.csv, output/review_thermal_check.csv,
output/review_capacity_factor_comparison.csv, output/review_start_year_counts.csv
and output/review_sensitivities.md.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

from panel_utils import (
    OUTPUT_DIR,
    build_full_fleet_frame,
    build_operating_power_frame,
    build_regression_frame,
    load_panel,
)

SCRIPT_DIR = Path(__file__).resolve().parent
OUT = Path(OUTPUT_DIR)
ROBUSTNESS_CSV = OUT / "review_cohort_gap_robustness.csv"
SIZES_CSV = OUT / "review_endpoint_group_sizes.csv"
THERMAL_CSV = OUT / "review_thermal_check.csv"
CAPACITY_FACTOR_CSV = OUT / "review_capacity_factor_comparison.csv"
START_YEAR_CSV = OUT / "review_start_year_counts.csv"
REPORT_MD = OUT / "review_sensitivities.md"

COHORTS = ["Before 1990", "1990-1999", "2000-2009"]
COHORT_TERMS = [f"cohort_{name}" for name in COHORTS]
ALL_COHORTS = [*COHORTS, "2010 or later"]


def load_stage(filename: str, name: str):
    """Load a numbered stage module without running its main()."""
    spec = importlib.util.spec_from_file_location(name, SCRIPT_DIR / filename)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {filename}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COMPONENT = load_stage("05_panel_regression.py", "component_stage")
ROBUSTNESS = load_stage("06_robustness.py", "robustness_stage")


def cohort_gaps(outcome: pd.Series, frame: pd.DataFrame, weights=None) -> dict[str, tuple[float, float]]:
    """Cohort coefficients (and clustered SEs) under the shared control design."""
    design = COMPONENT.common_design(frame, include_utilization=False)
    model = ROBUSTNESS.fit_clustered_model(
        outcome, design, frame["analysis_facility_id"], weights
    )
    return {
        cohort: (float(model.params[term]), float(model.bse[term]))
        for cohort, term in zip(COHORTS, COHORT_TERMS)
    }


def without_start_year(main: pd.DataFrame) -> pd.DataFrame:
    """Drop the records from a facility's own reported start year."""
    return main[main["fiscal_year"].ne(main["year_started"])].copy()


def is_last_operating_year(main: pd.DataFrame, panel: pd.DataFrame) -> pd.Series:
    """Mark the last fiscal year with waste throughput of lineages that stopped before FY2024."""
    operated = panel[pd.to_numeric(panel["throughput_t_year"], errors="coerce").gt(0)]
    last = operated.groupby("stable_site_id")["fiscal_year"].max()
    return main["fiscal_year"].eq(main["analysis_facility_id"].map(last)) & main["fiscal_year"].lt(2024)


# ---------------------------------------------------------------- 1. robustness
def robustness_table(panel: pd.DataFrame) -> pd.DataFrame:
    main = build_regression_frame(panel)
    operating = build_operating_power_frame(panel)
    cohort_counts = main.groupby("analysis_facility_id")["reported_start_year_cohort"].nunique()
    switching = set(cohort_counts[cohort_counts.gt(1)].index)
    in_2024 = set(main.loc[main["fiscal_year"].eq(2024), "analysis_facility_id"])

    def bounded(label: str) -> pd.DataFrame:
        frame = ROBUSTNESS.apply_engineering_bounds(operating, ROBUSTNESS.BOUND_SETS[label])
        return frame.dropna(subset=["log_efficiency_raw"]).copy()

    checks = [
        ("Primary sample", main, False),
        ("FY2005-FY2014 only", main[main["fiscal_year"].between(2005, 2014)].copy(), False),
        ("FY2015-FY2024 only", main[main["fiscal_year"].between(2015, 2024)].copy(), False),
        ("Each lineage weighted equally", main, True),
        ("Without lineages that have a narrow-margin link",
         main[~main["identity_lineage_uncertain"]].copy(), False),
        ("Without lineages whose cohort changes",
         main[~main["analysis_facility_id"].isin(switching)].copy(), False),
        ("Only lineages still in the sample in FY2024",
         main[main["analysis_facility_id"].isin(in_2024)].copy(), False),
        ("Without start-year records", without_start_year(main), False),
        ("Conservative engineering bounds", bounded("Conservative engineering bounds"), False),
        ("Broad engineering bounds", bounded("Broad engineering bounds"), False),
    ]
    rows = []
    for label, frame, equal in checks:
        weights = None
        if equal:
            weights = 1.0 / frame.groupby("analysis_facility_id")["analysis_facility_id"].transform("size")
        total = cohort_gaps(frame["log_efficiency_raw"], frame, weights)
        size = cohort_gaps(frame["log_generator_design_intensity"], frame, weights)
        factor = cohort_gaps(frame["log_electrical_capacity_factor"], frame, weights)
        utilization = cohort_gaps(np.log(frame["capacity_utilization_raw"]), frame, weights)
        counts = frame.groupby("reported_start_year_cohort", observed=True).size()
        for cohort in COHORTS:
            parts = size[cohort][0] + factor[cohort][0] - utilization[cohort][0]
            if abs(parts - total[cohort][0]) > 1e-8:
                raise RuntimeError(f"Identity fails: {label}, {cohort}")
            rows.append({
                "check": label,
                "records": int(len(frame)),
                "lineages": int(frame["analysis_facility_id"].nunique()),
                "reference_cohort_records": int(counts.get("2010 or later", 0)),
                "cohort": cohort,
                "cohort_records": int(counts.get(cohort, 0)),
                "total_gap": total[cohort][0],
                "total_gap_se": total[cohort][1],
                "generator_size_part": size[cohort][0],
                "generator_size_se": size[cohort][1],
                "capacity_factor_part": factor[cohort][0],
                "utilization_part": -utilization[cohort][0],
                "generator_size_share_pct": 100.0 * size[cohort][0] / total[cohort][0],
            })
    return pd.DataFrame(rows)


# ------------------------------------------------------------ 2. endpoint sizes
def endpoint_sizes(panel: pd.DataFrame) -> pd.DataFrame:
    fleet = build_full_fleet_frame(panel)
    first = fleet[fleet["fiscal_year"].eq(2005)].set_index("analysis_facility_id")
    last = fleet[fleet["fiscal_year"].eq(2024)].set_index("analysis_facility_id")
    if first.index.has_duplicates or last.index.has_duplicates:
        raise ValueError("Duplicate lineage in an endpoint year")
    both = first.index.intersection(last.index)
    same_episode = both[
        first.loc[both, "asset_episode_id"].astype(str).to_numpy()
        == last.loc[both, "asset_episode_id"].astype(str).to_numpy()
    ]
    years_observed = fleet.groupby("analysis_facility_id")["fiscal_year"].nunique()
    all_years = years_observed[years_observed.eq(fleet["fiscal_year"].nunique())].index
    groups = [
        ("All records", 2005, first),
        ("All records", 2024, last),
        ("Lineages in both years", 2005, first.loc[both]),
        ("Lineages in both years", 2024, last.loc[both]),
        ("In both years, same asset episode", 2005, first.loc[same_episode]),
        ("In both years, same asset episode", 2024, last.loc[same_episode]),
        ("Lineages in all 20 fiscal years", 2005, first.loc[all_years]),
        ("Lineages in all 20 fiscal years", 2024, last.loc[all_years]),
        ("Lineages in FY2005 only", 2005, first.loc[first.index.difference(both)]),
        ("Lineages in FY2024 only", 2024, last.loc[last.index.difference(both)]),
    ]
    rows = []
    for label, year, frame in groups:
        capacity = frame["capacity_t_day"]
        known = capacity.dropna()
        known = known[known.gt(0)]
        generator = frame["power_capacity_kw"].fillna(0).gt(0)

        def median_of(mask: pd.Series) -> float:
            values = capacity[mask].dropna()
            values = values[values.gt(0)]
            return float(values.median()) if len(values) else float("nan")

        rows.append({
            "group": label,
            "fiscal_year": year,
            "lineages": int(len(frame)),
            "with_capacity_reported": int(len(known)),
            "median_t_day": float(known.median()),
            "p25_t_day": float(known.quantile(0.25)),
            "p75_t_day": float(known.quantile(0.75)),
            "share_100_t_day_or_more_pct": 100.0 * float(known.ge(100).mean()),
            "share_300_t_day_or_more_pct": 100.0 * float(known.ge(300).mean()),
            "total_capacity_t_day": float(known.sum()),
            "with_generator": int(generator.sum()),
            "median_t_day_with_generator": median_of(generator),
            "median_t_day_without_generator": median_of(~generator),
            "continuous_operation_pct": 100.0 * float(frame["continuous_operation"].astype(float).mean()),
        })
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ 3. thermal
def thermal_check(panel: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    main = build_regression_frame(panel)
    sample = main[main["plausible_heating_value"]].copy()
    sample["log_heating_value"] = np.log(sample["heating_value_mj_kg"])
    samples = [
        ("Records with a plausible heating value", sample),
        ("Same, FY2007-FY2024 only", sample[sample["fiscal_year"].ge(2007)].copy()),
    ]
    rows = []
    for label, frame in samples:
        gross = cohort_gaps(frame["log_efficiency_raw"], frame)
        ratio = cohort_gaps(frame["log_thermal_conversion_proxy"], frame)
        heat = cohort_gaps(frame["log_heating_value"], frame)
        for cohort in COHORTS:
            if abs(ratio[cohort][0] + heat[cohort][0] - gross[cohort][0]) > 1e-8:
                raise RuntimeError(f"Thermal identity fails: {label}, {cohort}")
            rows.append({
                "sample": label,
                "records": int(len(frame)),
                "lineages": int(frame["analysis_facility_id"].nunique()),
                "cohort": cohort,
                "gross_mwh_t_gap": gross[cohort][0],
                "gross_mwh_t_gap_se": gross[cohort][1],
                "conversion_ratio_part": ratio[cohort][0],
                "conversion_ratio_se": ratio[cohort][1],
                "heating_value_part": heat[cohort][0],
                "heating_value_se": heat[cohort][1],
                "heating_value_share_pct": 100.0 * heat[cohort][0] / gross[cohort][0],
            })
    # The primary gap on all 6,511 records, for comparison with the subsample.
    primary = cohort_gaps(main["log_efficiency_raw"], main)
    for cohort in COHORTS:
        rows.append({
            "sample": "All RQ2 records (no heating value needed)",
            "records": int(len(main)),
            "lineages": int(main["analysis_facility_id"].nunique()),
            "cohort": cohort,
            "gross_mwh_t_gap": primary[cohort][0],
            "gross_mwh_t_gap_se": primary[cohort][1],
        })

    medians = (
        sample.groupby("reported_start_year_cohort", observed=True)
        .agg(
            records=("heating_value_mj_kg", "size"),
            median_heating_value_mj_kg=("heating_value_mj_kg", "median"),
            median_conversion_ratio_pct=("gross_thermal_conversion_ratio", lambda s: 100.0 * s.median()),
            median_gross_mwh_t=("energy_efficiency_raw_mwh_per_t", "median"),
        )
        .reindex(ALL_COHORTS)
        .reset_index()
    )
    by_year = sample.groupby("fiscal_year")["heating_value_mj_kg"].median()
    coverage = (
        main.groupby("reported_start_year_cohort", observed=True)["plausible_heating_value"]
        .mean().reindex(ALL_COHORTS) * 100.0
    )
    facts = {
        "rq2_records": int(len(main)),
        "plausible_records": int(len(sample)),
        "plausible_lineages": int(sample["analysis_facility_id"].nunique()),
        "yearly_median_min": float(by_year.min()),
        "yearly_median_max": float(by_year.max()),
        "coverage_by_cohort": {k: float(v) for k, v in coverage.items()},
    }
    return pd.DataFrame(rows), medians, facts


# ------------------------------------------------------- 4. start-year records
def capacity_factor_comparison(panel: pd.DataFrame) -> pd.DataFrame:
    """Capacity-factor differences at the same size, technology and year."""
    main = build_regression_frame(panel)
    rows = []
    settled = without_start_year(main)
    samples = (
        ("All records", main),
        ("Without start-year records", settled),
        ("Without start-year and last-year records", settled[~is_last_operating_year(settled, panel)].copy()),
    )
    for label, frame in samples:
        for cohort, (estimate, se) in cohort_gaps(frame["log_electrical_capacity_factor"], frame).items():
            rows.append({
                "sample": label,
                "records": int(len(frame)),
                "lineages": int(frame["analysis_facility_id"].nunique()),
                "cohort": cohort,
                "estimate": estimate,
                "standard_error": se,
                "ci_low": estimate - 1.96 * se,
                "ci_high": estimate + 1.96 * se,
            })
    return pd.DataFrame(rows)


def start_year_counts(panel: pd.DataFrame) -> pd.DataFrame:
    main = build_regression_frame(panel)
    years_since_start = main["fiscal_year"] - main["year_started"]
    newest = main["reported_start_year_cohort"].astype(str).eq("2010 or later")
    first = years_since_start.eq(0)
    factor = main["electrical_capacity_factor"]
    # Generator size inside the lineages seen in both endpoint years, where the
    # start year moved by less than five years (a later one suggests rebuilding).
    ends = {year: main[main["fiscal_year"].eq(year)].set_index("analysis_facility_id") for year in (2005, 2024)}
    both = ends[2005].index.intersection(ends[2024].index)
    old, new = ends[2005].loc[both], ends[2024].loc[both]
    same = (new["year_started"] - old["year_started"]).abs().lt(5)
    size = "generator_design_intensity_kw_per_t_day"
    change = new.loc[same, size] / old.loc[same, size] - 1
    rows = [
        ("start_year_records", int(first.sum()), len(main)),
        ("start_year_records_newest_cohort", int((first & newest).sum()), int(first.sum())),
        ("last_operating_year_records", int(is_last_operating_year(main, panel).sum()), len(main)),
        ("newest_start_year_records_fy2005_to_fy2014", int((newest & first & main["fiscal_year"].le(2014)).sum()),
         int((newest & main["fiscal_year"].le(2014)).sum())),
        ("newest_median_capacity_factor_start_year", float(factor[newest & first].median()), int((newest & first).sum())),
        ("newest_median_capacity_factor_year_after", float(factor[newest & years_since_start.eq(1)].median()),
         int((newest & years_since_start.eq(1)).sum())),
        ("same_start_median_generator_size_change_pct", 100 * float(change.median()), int(same.sum())),
        ("same_start_generator_size_changed_over_5pct", int(change.abs().gt(0.05).sum()), int(same.sum())),
        ("same_start_generator_size_up_over_5pct", int(change.gt(0.05).sum()), int(same.sum())),
    ]
    return pd.DataFrame(rows, columns=["measure", "value", "of"])


def main() -> int:
    panel = load_panel()
    robustness = robustness_table(panel)
    sizes = endpoint_sizes(panel)
    thermal, medians, facts = thermal_check(panel)
    comparison, start_counts = capacity_factor_comparison(panel), start_year_counts(panel)
    robustness.to_csv(ROBUSTNESS_CSV, index=False, float_format="%.6g")
    sizes.to_csv(SIZES_CSV, index=False, float_format="%.6g")
    thermal.to_csv(THERMAL_CSV, index=False, float_format="%.6g")
    comparison.to_csv(CAPACITY_FACTOR_CSV, index=False, float_format="%.6g")
    start_counts.to_csv(START_YEAR_CSV, index=False, float_format="%.6g")

    lines = [
        "# Review Sensitivity Checks (December 2026)",
        "",
        "All gaps are log differences from the 2010-or-later cohort under the shared control",
        "design (processing capacity, number of furnaces, technology, fiscal year), with",
        "standard errors clustered by lineage. These are descriptive, not causal.",
        "",
        "## 1. Cohort gaps in log gross MWh/t under each check",
        "",
        "Each cell is the total gap, with the generator-size part in parentheses.",
        "",
        "| Check | Records | Lineages | Before 1990 | 1990-1999 | 2000-2009 |",
        "|:--|--:|--:|:--|:--|:--|",
    ]
    for check, block in robustness.groupby("check", sort=False):
        cells = [
            f"{row.total_gap:.2f} ({row.generator_size_part:.2f})"
            for row in block.itertuples()
        ]
        lines.append(
            f"| {check} | {block['records'].iloc[0]:,} | {block['lineages'].iloc[0]:,} | "
            + " | ".join(cells) + " |"
        )
    lines += [
        "",
        "Generator-size part as a percentage of the total gap:",
        "",
        "| Check | Before 1990 | 1990-1999 | 2000-2009 | Reference-cohort records |",
        "|:--|--:|--:|--:|--:|",
    ]
    for check, block in robustness.groupby("check", sort=False):
        lines.append(
            f"| {check} | "
            + " | ".join(f"{v:.0f}%" for v in block["generator_size_share_pct"])
            + f" | {block['reference_cohort_records'].iloc[0]:,} |"
        )
    lines += [
        "",
        "## 2. Processing capacity of each group of lineages in FY2005 and FY2024",
        "",
        "| Group | FY | Lineages | Median t/day | 100 t/day or more | 300 t/day or more | Total t/day | With a generator |",
        "|:--|--:|--:|--:|--:|--:|--:|--:|",
    ]
    for row in sizes.itertuples():
        lines.append(
            f"| {row.group} | {row.fiscal_year} | {row.lineages:,} | {row.median_t_day:.0f} | "
            f"{row.share_100_t_day_or_more_pct:.1f}% | {row.share_300_t_day_or_more_pct:.1f}% | "
            f"{row.total_capacity_t_day:,.0f} | {row.with_generator:,} |"
        )
    lines += [
        "",
        "Median t/day by generator status:",
        "",
        "| Group | FY | With a generator | Without a generator | Continuous operation |",
        "|:--|--:|--:|--:|--:|",
    ]
    for row in sizes.itertuples():
        lines.append(
            f"| {row.group} | {row.fiscal_year} | {row.median_t_day_with_generator:.0f} | "
            f"{row.median_t_day_without_generator:.0f} | {row.continuous_operation_pct:.1f}% |"
        )
    lines += [
        "",
        "Appearing and disappearing records are administrative, not verified openings or closures.",
        "",
        "## 3. Thermal check",
        "",
        f"A heating value in the plausible range is reported for {facts['plausible_records']:,} of "
        f"{facts['rq2_records']:,} RQ2 records ({facts['plausible_lineages']} lineages). "
        f"The yearly median lies between {facts['yearly_median_min']:.2f} and "
        f"{facts['yearly_median_max']:.2f} MJ/kg. Coverage by cohort: "
        + ", ".join(f"{k} {v:.1f}%" for k, v in facts["coverage_by_cohort"].items()) + ".",
        "",
        "Gross thermal conversion ratio = gross MWh/t x 3.6 / heating value (MJ/kg). It is gross",
        "electricity over the reported energy content of the waste, not a verified plant efficiency.",
        "",
        "| Cohort | Records | Median heating value (MJ/kg) | Median conversion ratio | Median gross MWh/t |",
        "|:--|--:|--:|--:|--:|",
    ]
    for row in medians.itertuples():
        lines.append(
            f"| {row.reported_start_year_cohort} | {row.records:,} | "
            f"{row.median_heating_value_mj_kg:.2f} | {row.median_conversion_ratio_pct:.1f}% | "
            f"{row.median_gross_mwh_t:.3f} |"
        )
    lines += [
        "",
        "Exact split of the gap in log gross MWh/t (standard errors in parentheses):",
        "",
        "| Sample | Records | Cohort | Gap in gross MWh/t | Conversion-ratio part | Heating-value part |",
        "|:--|--:|:--|--:|--:|--:|",
    ]
    for row in thermal.itertuples():
        if pd.isna(getattr(row, "conversion_ratio_part")):
            lines.append(
                f"| {row.sample} | {row.records:,} | {row.cohort} | "
                f"{row.gross_mwh_t_gap:.3f} ({row.gross_mwh_t_gap_se:.3f}) | | |"
            )
            continue
        lines.append(
            f"| {row.sample} | {row.records:,} | {row.cohort} | "
            f"{row.gross_mwh_t_gap:.3f} ({row.gross_mwh_t_gap_se:.3f}) | "
            f"{row.conversion_ratio_part:.3f} ({row.conversion_ratio_se:.3f}) | "
            f"{row.heating_value_part:.3f} ({row.heating_value_se:.3f}) |"
        )
    lines += [
        "",
        "The two parts sum exactly to the gap. The heating value is the municipality's reported",
        "figure; FY2005-FY2006 values are converted from kcal/kg by a median rule in the parser,",
        "so the second sample drops those years.",
        "",
        "## 4. Capacity factor with and without start-year and last-year records",
        "",
        "An annual ratio assumes a full year of operation. Each cell is the difference from the",
        "2010-or-later cohort at the same processing capacity, furnace count, technology and year,",
        "with its 95% confidence interval.",
        "",
        "| Sample | Records | Lineages | Before 1990 | 1990-1999 | 2000-2009 |",
        "|:--|--:|--:|:--|:--|:--|",
    ]
    percent = lambda value: 100 * np.expm1(value)  # noqa: E731
    for sample, block in comparison.groupby("sample", sort=False):
        cells = [f"{percent(row.estimate):+.1f}% ({percent(row.ci_low):+.1f} to {percent(row.ci_high):+.1f})" for row in block.itertuples()]
        lines.append(f"| {sample} | {block['records'].iloc[0]:,} | {block['lineages'].iloc[0]:,} | " + " | ".join(cells) + " |")
    lines += ["", start_counts.to_markdown(index=False, floatfmt=".3f")]
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {ROBUSTNESS_CSV.name}, {SIZES_CSV.name}, {THERMAL_CSV.name}, "
          f"{CAPACITY_FACTOR_CSV.name}, {START_YEAR_CSV.name}, {REPORT_MD.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
