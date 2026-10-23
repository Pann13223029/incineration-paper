#!/usr/bin/env python3
"""Sensitivity checks raised in the October 2026 examiner review.

1. Entry model adjusted for prior-year continuous operation.
2. Entry models that keep the 20 events whose prior-year reported age is
   negative (missing-age indicator; age-free model).
3. Firth intercept correction (FLIC) for the standardized absolute risks.
4. An exact entry/exit/continuing decomposition of the all-record
   installed-capacity rise (Melitz and Polanec, 2015).
5. Lineage-clustered 95% intervals for each common-control cohort component
   (Figure 4C), which the component stage reports only for the direct gap.

Outputs: output/examiner_sensitivities.csv, output/examiner_sensitivities.md
and output/component_intervals.csv.
"""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.optimize import brentq

from panel_utils import (
    OUTPUT_DIR,
    build_adoption_frame,
    build_adoption_model_frame,
    build_full_fleet_frame,
    build_regression_frame,
    load_panel,
)
from rare_event_utils import cluster_bootstrap_coefficients, fit_firth_logit


REPETITIONS = int(os.environ.get("EXAMINER_BOOTSTRAP_REPETITIONS", "499"))
SEED = 20261023
MISSING_AGE = -999.0
CAPACITIES = [24.0, 60.0, 100.0, 120.0, 300.0]
CSV_PATH = Path(OUTPUT_DIR) / "examiner_sensitivities.csv"
MD_PATH = Path(OUTPUT_DIR) / "examiner_sensitivities.md"
INTERVALS_PATH = Path(OUTPUT_DIR) / "component_intervals.csv"
SCRIPT_DIR = Path(__file__).resolve().parent


def entry_design(frame: pd.DataFrame, *, age: str, continuous: bool) -> pd.DataFrame:
    """Primary five-parameter design with optional age handling and operation flag."""
    columns: dict[str, pd.Series] = {}
    lag_age = frame["lag_facility_age_years"].astype(float)
    if age == "primary":
        columns["age_per_10y"] = lag_age / 10.0
    elif age == "indicator":
        missing = lag_age.eq(MISSING_AGE)
        columns["age_per_10y"] = lag_age.where(~missing, 0.0) / 10.0
        columns["age_missing"] = missing.astype(float)
    columns["log_processing_capacity"] = np.log1p(frame["lag_capacity_t_day"] / 100.0)
    columns["calendar_per_5y"] = (frame["fiscal_year"] - 2014.5) / 5.0
    columns["log_elapsed_risk"] = np.log1p(frame["elapsed_at_risk_years"])
    if continuous:
        columns["lag_continuous_operation"] = frame["lag_continuous_operation"].astype(float)
    design = pd.DataFrame(columns, index=frame.index)
    if not np.isfinite(design.to_numpy(float)).all():
        raise ValueError("Sensitivity design contains non-finite values")
    return sm.add_constant(design, has_constant="add")


def fit_with_bootstrap(frame: pd.DataFrame, label: str, **design_options) -> dict:
    design = entry_design(frame, **design_options)
    fit_frame = frame.copy()
    for column in design.columns:
        fit_frame[column] = design[column]
    fit_frame["event"] = fit_frame["adopt_power_this_year"].astype(float)
    result = fit_firth_logit(design, fit_frame["event"])
    if not result.converged:
        raise RuntimeError(f"Firth model failed to converge: {label}")
    draws = cluster_bootstrap_coefficients(
        fit_frame,
        list(design.columns),
        "event",
        "analysis_facility_id",
        repetitions=REPETITIONS,
        seed=SEED,
    )
    contrast = np.log(2.0)
    odds = np.exp(draws["log_processing_capacity"].to_numpy(float) * contrast)
    row = {
        "check": label,
        "rows": int(len(frame)),
        "lineages": int(frame["analysis_facility_id"].nunique()),
        "events": int(frame["adopt_power_this_year"].sum()),
        "odds_ratio_300_vs_100": float(
            np.exp(result.params["log_processing_capacity"] * contrast)
        ),
        "bootstrap_ci_low": float(np.quantile(odds, 0.025)),
        "bootstrap_ci_high": float(np.quantile(odds, 0.975)),
        "bootstrap_repetitions": int(len(draws)),
    }
    if "lag_continuous_operation" in design.columns:
        samples = draws["lag_continuous_operation"].to_numpy(float)
        row["continuous_operation_odds_ratio"] = float(
            np.exp(result.params["lag_continuous_operation"])
        )
        row["continuous_operation_ci_low"] = float(np.exp(np.quantile(samples, 0.025)))
        row["continuous_operation_ci_high"] = float(np.exp(np.quantile(samples, 0.975)))
    return {"row": row, "design": design, "result": result, "frame": fit_frame}


def flic_risks(bundle: dict) -> list[dict]:
    """Re-estimate the intercept so mean predicted risk equals observed risk."""
    design = bundle["design"]
    params = bundle["result"].params[design.columns].to_numpy(float)
    base = design.to_numpy(float)
    events = bundle["frame"]["event"].to_numpy(float)
    slopes_only = base[:, 1:] @ params[1:]

    def mean_gap(intercept: float) -> float:
        return float((1 / (1 + np.exp(-(intercept + slopes_only)))).mean() - events.mean())

    flic_intercept = brentq(mean_gap, params[0] - 10, params[0] + 10)
    scale = list(design.columns).index("log_processing_capacity")
    rows = []
    for capacity in CAPACITIES:
        shifted = base.copy()
        shifted[:, scale] = np.log1p(capacity / 100.0)
        firth = 1 / (1 + np.exp(-(shifted @ params)))
        flic = 1 / (1 + np.exp(-(flic_intercept + shifted[:, 1:] @ params[1:])))
        rows.append(
            {
                "check": f"Standardized risk at {capacity:g} t/day",
                "firth_per_1000": float(firth.mean() * 1000),
                "flic_per_1000": float(flic.mean() * 1000),
            }
        )
    fitted = 1 / (1 + np.exp(-(base @ params)))
    rows.append(
        {
            "check": "Mean predicted vs observed annual risk",
            "firth_per_1000": float(fitted.mean() * 1000),
            "flic_per_1000": float(events.mean() * 1000),
        }
    )
    return rows


def composition_decomposition() -> list[dict]:
    """Exact Melitz-Polanec split of the FY2005-FY2024 all-record change."""
    fleet = build_full_fleet_frame(load_panel())
    installed = fleet["power_capacity_kw"].fillna(0).gt(0)
    years = {
        year: dict(zip(fleet.loc[fleet["fiscal_year"].eq(year), "analysis_facility_id"],
                       installed[fleet["fiscal_year"].eq(year)]))
        for year in (2005, 2024)
    }
    start, end = years[2005], years[2024]
    common = set(start) & set(end)
    exits = set(start) - common
    entries = set(end) - common

    def share(ids: set, values: dict) -> float:
        return 100 * np.mean([values[i] for i in ids])

    p_start, p_end = share(set(start), start), share(set(end), end)
    common_start, common_end = share(common, start), share(common, end)
    entry_weight = len(entries) / len(end)
    exit_weight = len(exits) / len(start)
    within = common_end - common_start
    entry = entry_weight * (share(entries, end) - common_end)
    exit_ = exit_weight * (common_start - share(exits, start))
    total = p_end - p_start
    if abs(within + entry + exit_ - total) > 1e-9:
        raise RuntimeError("Composition decomposition does not add up")
    return [
        {"check": "Composition: total change (points)", "value": total},
        {"check": "Composition: continuing lineages (points)", "value": within},
        {"check": "Composition: appearing records (points)", "value": entry},
        {"check": "Composition: disappearing records (points)", "value": exit_},
        {"check": "Composition: continuing lineages", "value": len(common)},
        {"check": "Composition: appearing lineages", "value": len(entries)},
        {"check": "Composition: disappearing lineages", "value": len(exits)},
    ]


def component_intervals(panel: pd.DataFrame) -> pd.DataFrame:
    """Clustered 95% intervals for the Figure 4C components, same models as the component stage."""
    spec = importlib.util.spec_from_file_location(
        "scientific_revision", SCRIPT_DIR / "05b_scientific_revision.py"
    )
    revision = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(revision)
    frame = build_regression_frame(panel)
    design = revision.load_component_stage().common_design(frame, include_utilization=False)
    groups = frame["analysis_facility_id"]
    outcomes = {
        "log_design_component": (frame["log_generator_design_intensity"], 1.0),
        "log_capacity_factor_component": (frame["log_electrical_capacity_factor"], 1.0),
        "negative_log_utilization_component": (np.log(frame["capacity_utilization_raw"]), -1.0),
        "direct_log_gross_intensity_difference": (frame["log_efficiency_raw"], 1.0),
    }
    rows = []
    for component, (outcome, sign) in outcomes.items():
        model = revision.clustered_ols(outcome, design, groups)
        for term, cohort in zip(revision.COHORT_TERMS, ["Before 1990", "1990-1999", "2000-2009"]):
            estimate = sign * float(model.params[term])
            se = float(model.bse[term])
            rows.append({
                "cohort": cohort,
                "component": component,
                "estimate": estimate,
                "standard_error": se,
                "ci_low": estimate - 1.96 * se,
                "ci_high": estimate + 1.96 * se,
                "observations": int(len(frame)),
                "lineages": int(groups.nunique()),
            })
    return pd.DataFrame(rows)


def main() -> int:
    panel = load_panel()
    adoption = build_adoption_frame(panel)
    primary = build_adoption_model_frame(panel, adoption, exact_year_only=True)

    # Keep rows whose prior-year age is missing (negative reported ages are
    # set to missing upstream) by giving them a marker value.
    marked = adoption.copy()
    missing_age = marked["facility_age_years"].isna()
    marked.loc[missing_age, "facility_age_years"] = MISSING_AGE
    marked["age_band"] = marked["age_band"].astype(object).where(~missing_age, "missing")
    expanded = build_adoption_model_frame(panel, marked, exact_year_only=True)

    continuous_events = int(
        primary.loc[primary["lag_continuous_operation"].astype(bool), "adopt_power_this_year"].sum()
    )
    continuous_rows = int(primary["lag_continuous_operation"].astype(bool).sum())

    fits = [
        fit_with_bootstrap(primary, "Primary (reproduction)", age="primary", continuous=False),
        fit_with_bootstrap(primary, "Primary + prior-year continuous operation", age="primary", continuous=True),
        fit_with_bootstrap(expanded, "All events, missing-age indicator", age="indicator", continuous=False),
        fit_with_bootstrap(expanded, "All events, no age term", age="none", continuous=False),
        fit_with_bootstrap(expanded, "All events, missing-age indicator + continuous operation", age="indicator", continuous=True),
    ]
    model_rows = pd.DataFrame([bundle["row"] for bundle in fits])
    risk_rows = pd.DataFrame(flic_risks(fits[0]))
    composition = pd.DataFrame(composition_decomposition())
    output = pd.concat([model_rows, risk_rows, composition], ignore_index=True)
    output.to_csv(CSV_PATH, index=False, float_format="%.6g")
    component_intervals(panel).to_csv(INTERVALS_PATH, index=False, float_format="%.6g")

    lines = [
        "# Examiner-Review Sensitivity Checks",
        "",
        f"Whole-lineage bootstrap: {REPETITIONS} replications per model, seed {SEED}.",
        f"Primary frame: {continuous_events} of {int(primary['adopt_power_this_year'].sum())} events "
        f"occur in the {continuous_rows:,} rows with prior-year continuous operation.",
        "",
        "## Entry models (300-versus-100 t/day odds ratio)",
        "",
        "| Check | Rows | Events | OR | 95% CI | Continuous-operation OR (95% CI) |",
        "|:--|--:|--:|--:|:--|:--|",
    ]
    for _, row in model_rows.iterrows():
        operation = ""
        if pd.notna(row.get("continuous_operation_odds_ratio")):
            operation = (
                f"{row['continuous_operation_odds_ratio']:.2f} "
                f"({row['continuous_operation_ci_low']:.2f}-{row['continuous_operation_ci_high']:.2f})"
            )
        lines.append(
            f"| {row['check']} | {row['rows']:,} | {row['events']} | "
            f"{row['odds_ratio_300_vs_100']:.2f} | "
            f"{row['bootstrap_ci_low']:.2f}-{row['bootstrap_ci_high']:.2f} | {operation} |"
        )
    lines += ["", "## Absolute risk: Firth vs intercept-corrected (FLIC), per 1,000 plant-years", "",
              "| Quantity | Firth | FLIC |", "|:--|--:|--:|"]
    for _, row in risk_rows.iterrows():
        lines.append(f"| {row['check']} | {row['firth_per_1000']:.2f} | {row['flic_per_1000']:.2f} |")
    lines += ["", "The last row compares the Firth mean prediction (left) with the observed rate (right).",
              "", "## All-record installed-capacity change, FY2005 to FY2024", "",
              "| Component | Value |", "|:--|--:|"]
    for _, row in composition.iterrows():
        value = row["value"]
        shown = f"{value:,.0f}" if "lineages" in row["check"] and "(points)" not in row["check"] else f"{value:.2f}"
        lines.append(f"| {row['check'].replace('Composition: ', '')} | {shown} |")
    lines += ["", "Components sum exactly to the total (Melitz and Polanec, 2015). "
              "Appearing and disappearing records are administrative, not verified openings or closures."]
    MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {CSV_PATH}, {MD_PATH} and {INTERVALS_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
