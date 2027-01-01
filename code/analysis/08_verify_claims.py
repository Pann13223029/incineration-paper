"""Verify high-risk paper claims against current generated evidence.

This verifier intentionally separates evidence-integrity checks from prose
checks. Canonical numbers are recomputed from generated CSVs and compared with
stage manifests before any manuscript wording is accepted.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import Any, Iterable

import numpy as np
import pandas as pd


REPO_ROOT = Path(__file__).resolve().parents[2]
ANALYSIS_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = REPO_ROOT / "output"
MANIFEST_DIR = OUTPUT_DIR / "manifests"
REPORT_PATH = OUTPUT_DIR / "claim_verification.md"
CLAIM_MAP_PATH = OUTPUT_DIR / "claim_evidence_map.md"

if str(ANALYSIS_DIR) not in sys.path:
    sys.path.insert(0, str(ANALYSIS_DIR))

from panel_utils import (  # noqa: E402
    build_adoption_frame,
    build_adoption_model_frame,
    build_regression_frame,
    sha256_manifest_path,
    write_stage_manifest,
)


DOCUMENTS = {
    "manuscript_md": REPO_ROOT / "paper" / "manuscript" / "paper.md",
    "manuscript_tex": REPO_ROOT / "paper" / "manuscript" / "paper.tex",
    "professor_manuscript_md": (
        REPO_ROOT / "paper" / "manuscript" / "professor" / "paper.md"
    ),
    "professor_manuscript_tex": (
        REPO_ROOT / "paper" / "manuscript" / "professor" / "paper.tex"
    ),
    "supplement": REPO_ROOT / "paper" / "supplement" / "supplement.md",
    # The submitted thesis is built from the professor sources; it alone
    # reports the entry/exit split of the endpoint change.
    "assignment_thesis_md": (
        REPO_ROOT / "paper" / "submission" / "graduation-research-ii" / "assignment-thesis.md"
    ),
    "professor_lineage": (
        REPO_ROOT
        / "paper"
        / "notes"
        / "positioning"
        / "professor-comparator-method-lineage.md"
    ),
}

CORE_STAGES = [
    "02_parse_facility_panel",
    "02a_build_facility_identity",
    "02b_build_raw_data_manifest",
    "02c_build_linkage_validation_packet",
    "04_eda_facility",
    "05_fleet_decomposition",
    "05a_power_adoption",
    "05_panel_regression",
    "05b_scientific_revision",
    "06_robustness",
    "06a_data_quality_sensitivity",
    "06b_identifier_gap_audit",
]

ADOPTION_FOCAL_TERMS = [
    "age_10-19 yrs",
    "age_20-29 yrs",
    "age_30+ yrs",
    "log_processing_capacity",
]


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_manifest(stage: str) -> dict[str, Any]:
    return load_json(MANIFEST_DIR / f"{stage}.json")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def close(left: float, right: float, tolerance: float = 1e-6) -> bool:
    return math.isclose(float(left), float(right), rel_tol=tolerance, abs_tol=tolerance)


def clean_identifier(series: pd.Series) -> set[str]:
    cleaned = series.dropna().astype("string").str.strip()
    cleaned = cleaned[~cleaned.isin(["", "nan", "None", "<NA>"])]
    return set(cleaned.tolist())


def parse_diagnostic_table(path: Path) -> dict[str, dict[str, float]]:
    """Parse the generated legacy-versus-sizing diagnostic table."""
    rows: dict[str, dict[str, float]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        if len(cells) != 5 or cells[0] not in {
            "facility_age_years",
            "capacity_100t",
            "capacity_utilization_raw",
            "log_generator_design_intensity",
        }:
            continue
        values: list[float] = []
        for value in cells[1:]:
            values.append(float(value) if value.lower() != "nan" else math.nan)
        rows[cells[0]] = {
            "legacy_coefficient": values[0],
            "legacy_p_value": values[1],
            "sizing_adjusted_coefficient": values[2],
            "sizing_adjusted_p_value": values[3],
        }
    required = {
        "facility_age_years",
        "capacity_100t",
        "capacity_utilization_raw",
        "log_generator_design_intensity",
    }
    if set(rows) != required:
        missing = sorted(required - set(rows))
        raise ValueError(f"Regression diagnostic table is incomplete: {missing}")
    return rows


def build_metrics() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Recompute canonical metrics and return evidence audit assertions."""
    assertions: list[dict[str, Any]] = []

    def assert_evidence(check_id: str, condition: bool, detail: str) -> None:
        assertions.append(
            {
                "type": "evidence_integrity",
                "id": check_id,
                "passed": bool(condition),
                "detail": detail,
            }
        )

    manifests = {stage: load_manifest(stage) for stage in CORE_STAGES}
    python_versions = sorted({manifest["python"] for manifest in manifests.values()})
    assert_evidence(
        "core_manifest_python",
        len(python_versions) == 1,
        f"Core manifest Python versions: {', '.join(python_versions)}",
    )
    current_code_hashes = {
        str(path.relative_to(REPO_ROOT)): sha256_file(path)
        for path in sorted(ANALYSIS_DIR.glob("*.py"))
    }
    manifest_hash_failures: list[str] = []
    for stage, manifest in manifests.items():
        script = manifest.get("script", "")
        if (
            not script
            or manifest.get("script_sha256")
            != sha256_file(REPO_ROOT / script)
            or manifest.get("analysis_code_sha256") != current_code_hashes
        ):
            manifest_hash_failures.append(f"{stage}: code hash mismatch")
        for kind in ("input", "output"):
            paths = manifest.get(f"{kind}s", [])
            recorded = manifest.get(f"{kind}_sha256", {})
            if set(recorded) != set(paths):
                manifest_hash_failures.append(f"{stage}: {kind} hash keys mismatch")
                continue
            for relative in paths:
                try:
                    current_hash = sha256_manifest_path(relative)
                except (FileNotFoundError, subprocess.CalledProcessError):
                    manifest_hash_failures.append(
                        f"{stage}: missing {kind} {relative}"
                    )
                    continue
                if recorded[relative] != current_hash:
                    manifest_hash_failures.append(
                        f"{stage}: {kind} hash mismatch for {relative}"
                    )
    assert_evidence(
        "canonical_stage_hashes",
        not manifest_hash_failures,
        (
            "All canonical stage script, analysis-code, input, and output hashes match."
            if not manifest_hash_failures
            else "; ".join(manifest_hash_failures[:20])
        ),
    )

    # Raw-source provenance.
    raw_manifest = pd.read_csv(OUTPUT_DIR / "raw_data_manifest.csv", dtype="string")
    schema_map = pd.read_csv(OUTPUT_DIR / "raw_workbook_schema_map.csv", dtype="string")
    present_raw = raw_manifest[raw_manifest["file_status"].eq("present")].copy()
    configured_years = raw_manifest["fiscal_year"].nunique()
    raw_hash_failures: list[str] = []
    for row in present_raw.itertuples(index=False):
        path = REPO_ROOT / row.repository_path
        if not path.exists() or sha256_file(path) != row.sha256:
            raw_hash_failures.append(row.filename)
    schema_counts = schema_map.groupby("fiscal_year")["standardized_field"].nunique()
    schema_duplicates = int(
        schema_map.duplicated(["fiscal_year", "standardized_field"], keep=False).sum()
    )
    assert_evidence(
        "raw_workbook_hashes",
        not raw_hash_failures,
        (
            f"Recomputed SHA-256 for {len(present_raw)} workbooks; mismatches: "
            f"{', '.join(raw_hash_failures) if raw_hash_failures else 'none'}"
        ),
    )
    assert_evidence(
        "raw_schema_grain",
        schema_duplicates == 0 and schema_counts.nunique() == 1,
        (
            f"Schema-map duplicate year-fields: {schema_duplicates}; "
            f"fields per year: {sorted(schema_counts.unique().tolist())}"
        ),
    )
    assert_evidence(
        "retrieval_time_boundary",
        raw_manifest["retrieval_timestamp_utc"].eq("unavailable").all()
        and raw_manifest["file_mtime_utc"].eq("unavailable_not_persisted").all()
        and raw_manifest["repository_commit_timestamp"].ne("unavailable").all(),
        (
            "Original retrieval time and volatile checkout mtime are explicitly "
            "unavailable; deterministic repository commit timestamps are separate."
        ),
    )
    provenance_meta = manifests["02b_build_raw_data_manifest"]["metadata"]
    assert_evidence(
        "provenance_manifest_sync",
        int(provenance_meta["present_workbooks"]) == len(present_raw)
        and int(provenance_meta["configured_fiscal_years"]) == configured_years,
        (
            f"Provenance CSV has {len(present_raw)}/{configured_years} present/configured; "
            "stage manifest agrees."
        ),
    )

    # Stable administrative-lineage identity.
    identified = pd.read_csv(
        REPO_ROOT / "data" / "processed" / "incineration_panel_identified.csv",
        dtype={
            "facility_code": "string",
            "stable_site_id": "string",
            "asset_episode_id": "string",
        },
    )
    identity_meta = manifests["02a_build_facility_identity"]["metadata"]
    stable_sites = int(identified["stable_site_id"].nunique())
    asset_episodes = int(identified["asset_episode_id"].nunique())
    duplicate_site_year_rows = int(
        identified.duplicated(["stable_site_id", "fiscal_year"], keep=False).sum()
    )
    maximum_years_per_site = int(
        identified.groupby("stable_site_id")["fiscal_year"].nunique().max()
    )
    fy2019 = identified[identified["fiscal_year"].eq(2019)]
    fy2020 = identified[identified["fiscal_year"].eq(2020)]
    fy2009 = identified[identified["fiscal_year"].eq(2009)]
    fy2013 = identified[identified["fiscal_year"].eq(2013)]
    official_overlap = len(
        clean_identifier(fy2019["facility_code"])
        & clean_identifier(fy2020["facility_code"])
    )
    stable_overlap = len(
        clean_identifier(fy2019["stable_site_id"])
        & clean_identifier(fy2020["stable_site_id"])
    )
    gap_official_overlap = len(
        clean_identifier(fy2009["facility_code"])
        & clean_identifier(fy2013["facility_code"])
    )
    gap_stable_overlap = len(
        clean_identifier(fy2009["stable_site_id"])
        & clean_identifier(fy2013["stable_site_id"])
    )
    collapsed_duplicate_rows = int(
        (identified["source_record_multiplicity"].fillna(1).astype(int) - 1).sum()
    )
    low_margin = pd.read_csv(
        OUTPUT_DIR / "identity_low_margin_links.csv",
        dtype={
            "source_record_id": "string",
            "identity_predecessor_record_id": "string",
            "identity_match_current_alternative_record_id": "string",
            "identity_match_prior_competitor_record_id": "string",
        },
    )
    matched = ~identified["identity_match_method"].eq("new_site")
    minimum_match_score = float(identity_meta["minimum_match_score"])
    minimum_unambiguous_margin = float(
        identity_meta["minimum_unambiguous_margin"]
    )
    expected_uncertain = matched & identified["identity_match_margin"].lt(
        minimum_unambiguous_margin
    )
    observed_uncertain = identified["identity_match_uncertain"].fillna(False).astype(bool)
    strong_override = identified[
        "identity_match_strong_evidence_override"
    ].fillna(False).astype(bool)
    low_margin_assignments = int(observed_uncertain.sum())
    uncertain_lineages = int(
        identified.loc[observed_uncertain, "stable_site_id"].nunique()
    )
    expected_uncertain_ids = set(
        identified.loc[observed_uncertain, "source_record_id"].astype(str)
    )
    exposed_uncertain_ids = set(low_margin["source_record_id"].astype(str))
    observed_minimum_margin = np.minimum(
        identified.loc[matched, "identity_match_current_row_margin"].to_numpy(float),
        identified.loc[matched, "identity_match_prior_record_margin"].to_numpy(float),
    )
    ordered_episodes = identified.sort_values(["asset_episode_id", "fiscal_year"])
    continued_start_resets = int(
        ordered_episodes.groupby("asset_episode_id")["year_started"]
        .diff()
        .abs()
        .ge(3)
        .sum()
    )
    identity_values = {
        "raw_source_rows": int(identity_meta.get("raw_source_rows", len(identified))),
        "retained_rows": len(identified),
        "stable_sites": stable_sites,
        "asset_episodes": asset_episodes,
        "duplicate_site_year_rows": duplicate_site_year_rows,
        "maximum_years_per_site": maximum_years_per_site,
        "fy2020_official_code_overlap": official_overlap,
        "fy2020_stable_site_overlap": stable_overlap,
        "fy2009_fy2013_official_code_overlap": gap_official_overlap,
        "fy2009_fy2013_stable_site_overlap": gap_stable_overlap,
        "collapsed_exact_duplicate_rows": collapsed_duplicate_rows,
        "low_margin_assignments": low_margin_assignments,
        "uncertain_lineages": uncertain_lineages,
    }
    assert_evidence(
        "stable_site_unique_grain",
        duplicate_site_year_rows == 0,
        f"Duplicate stable-lineage-year rows: {duplicate_site_year_rows}",
    )
    assert_evidence(
        "identity_duplicate_and_episode_guards",
        collapsed_duplicate_rows
        == int(identity_meta["collapsed_exact_duplicate_rows"])
        and identified["source_record_id"].is_unique
        and continued_start_resets == 0,
        (
            f"Collapsed exact duplicate rows: {collapsed_duplicate_rows}; "
            f"unique canonical record IDs: {identified['source_record_id'].is_unique}; "
            f"continued episode start-year resets >=3 years: {continued_start_resets}."
        ),
    )
    assert_evidence(
        "identity_executable_guardrails",
        int(identity_meta.get("golden_same_link_checks", 0)) >= 3
        and int(identity_meta.get("golden_separation_checks", 0)) >= 3
        and int(identity_meta.get("permutation_invariance_prefectures", 0)) >= 6
        and int(identity_meta.get("insertion_invariance_prefectures", 0)) >= 6
        and identified.loc[matched, "identity_match_score"].ge(
            minimum_match_score
        ).all()
        and np.allclose(
            observed_minimum_margin,
            identified.loc[matched, "identity_match_margin"].to_numpy(float),
        )
        and expected_uncertain.equals(observed_uncertain)
        and not (observed_uncertain & ~strong_override).any()
        and low_margin_assignments
        == int(identity_meta.get("uncertain_links_exposed", -1))
        and len(low_margin) == low_margin_assignments
        and not low_margin["source_record_id"].duplicated().any()
        and expected_uncertain_ids == exposed_uncertain_ids
        and low_margin["identity_match_strong_evidence_override"]
        .fillna(False)
        .astype(bool)
        .all()
        and int(identity_meta.get("accepted_subthreshold_links", -1)) == 0
        and int(identity_meta.get("accepted_weak_ambiguous_links", -1)) == 0,
        (
            "Golden, permutation, insertion, threshold, two-sided-margin, and "
            "uncertainty-exposure guardrails agree; "
            f"{low_margin_assignments} accepted uncertain links across "
            f"{uncertain_lineages} lineages are exposed exactly once."
        ),
    )
    assert_evidence(
        "identity_manifest_sync",
        int(
            identity_meta.get(
                "retained_unique_source_records",
                identity_meta.get("source_rows", len(identified)),
            )
        )
        == len(identified)
        and int(identity_meta["stable_sites"]) == stable_sites
        and int(identity_meta["asset_episodes"]) == asset_episodes
        and int(identity_meta["duplicate_site_year_rows"])
        == duplicate_site_year_rows
        and int(identity_meta["maximum_years_per_site"]) == maximum_years_per_site
        and int(identity_meta["fy2020_official_code_overlap"]) == official_overlap
        and int(identity_meta["fy2020_stable_site_overlap"]) == stable_overlap,
        (
            f"Recomputed {len(identified):,} retained records, {stable_sites} stable administrative lineages, "
            f"{asset_episodes} asset episodes, "
            f"and FY2019-FY2020 overlaps {official_overlap} official/{stable_overlap} stable."
        ),
    )
    assert_evidence(
        "official_code_regime_break",
        official_overlap == 0 and stable_overlap > 0,
        (
            f"FY2019-FY2020 official-code overlap is {official_overlap}; "
            f"administrative-lineage overlap is {stable_overlap}."
        ),
    )

    # FY2024 fleet count-volume decomposition.
    fleet = pd.read_csv(OUTPUT_DIR / "fleet_decomposition.csv")
    turnover = pd.read_csv(OUTPUT_DIR / "fleet_turnover_decomposition.csv")
    fy2024_rows = fleet[fleet["fiscal_year"].eq(2024)]
    if len(fy2024_rows) != 1:
        raise ValueError(f"Expected one FY2024 fleet row, found {len(fy2024_rows)}")
    fy2024 = fy2024_rows.iloc[0]
    facility_participation = (
        fy2024["installed_generation_facilities"] / fy2024["facilities"] * 100
    )
    throughput_coverage = (
        fy2024["positive_output_throughput_t"] / fy2024["total_throughput_t"] * 100
    )
    active_positive_output_share = (
        fy2024["positive_output_facilities"]
        / fy2024["positive_throughput_facilities"]
        * 100
    )
    active_installed_share = (
        fy2024["active_installed_generation_facilities"]
        / fy2024["positive_throughput_facilities"]
        * 100
    )
    all_record_positive_output_share = (
        fy2024["positive_output_facilities"] / fy2024["facilities"] * 100
    )
    valid_throughput_coverage = (
        fy2024["valid_output_throughput_t"] / fy2024["total_throughput_t"] * 100
    )
    fleet_identity_error = float(
        (fleet["fleet_valid_gross_mwh_t"] - fleet["identity_product_mwh_t"])
        .abs()
        .max()
    )
    fleet_meta = manifests["05_fleet_decomposition"]["metadata"]
    segments = pd.read_csv(OUTPUT_DIR / "fy2024_fleet_segments.csv")
    assert_evidence(
        "fy2024_fleet_arithmetic",
        close(facility_participation, fy2024["facility_participation_pct"])
        and close(throughput_coverage, fy2024["throughput_coverage_pct"])
        and close(
            active_positive_output_share,
            fy2024["active_positive_output_facility_share_pct"],
        )
        and close(
            active_installed_share,
            fy2024["active_installed_generation_facility_share_pct"],
        )
        and close(
            all_record_positive_output_share,
            fy2024["positive_output_facility_share_pct"],
        )
        and close(
            valid_throughput_coverage,
            fy2024["engineering_valid_throughput_coverage_pct"],
        ),
        (
            "FY2024 recomputed installed all/active and output all/active shares: "
            f"{facility_participation:.6f}/{active_installed_share:.6f}/"
            f"{all_record_positive_output_share:.6f}/"
            f"{active_positive_output_share:.6f}; throughput/valid-throughput: "
            f"{throughput_coverage:.6f}/"
            f"{valid_throughput_coverage:.6f}%."
        ),
    )
    assert_evidence(
        "fleet_decomposition_identity",
        fleet_identity_error < 1e-12,
        f"Maximum fleet decomposition identity error: {fleet_identity_error:.3e}",
    )
    assert_evidence(
        "fy2024_segment_totals",
        int(segments["facility_rows"].sum()) == int(fy2024["facilities"])
        and close(segments["facility_share_pct"].sum(), 100.0)
        and int(
            segments.loc[
                segments["segment"].isin(
                    ["Operating generator", "Operating non-generator"]
                ),
                "facility_rows",
            ].sum()
        )
        == int(fy2024["positive_throughput_facilities"]),
        (
            f"FY2024 segment rows sum to {int(segments['facility_rows'].sum())}; "
            f"facility shares sum to {segments['facility_share_pct'].sum():.6f}%; "
            f"positive-throughput rows total {int(fy2024['positive_throughput_facilities'])}."
        ),
    )
    turnover_index = turnover.set_index(["analysis_group", "fiscal_year"])

    def turnover_row(group: str, year: int) -> pd.Series:
        return turnover_index.loc[(group, year)]

    all_2005 = turnover_row("All endpoint records", 2005)
    all_2024 = turnover_row("All endpoint records", 2024)
    common_2005 = turnover_row("Endpoint-common lineages", 2005)
    common_2024 = turnover_row("Endpoint-common lineages", 2024)
    episode_2005 = turnover_row("Endpoint-common same-episode lineages", 2005)
    episode_2024 = turnover_row("Endpoint-common same-episode lineages", 2024)
    only_2005 = turnover_row("2005-only lineages", 2005)
    only_2024 = turnover_row("2024-only lineages", 2024)
    assert_evidence(
        "fleet_turnover_composition",
        len(turnover) == 10
        and int(common_2005["lineages"]) == 732
        and int(common_2024["lineages"]) == 732
        and int(episode_2005["lineages"]) == 678
        and int(episode_2024["lineages"]) == 678
        and int(only_2005["lineages"]) == 586
        and int(only_2024["lineages"]) == 282
        and close(all_2005["installed_capacity_share_pct"], 21.62367223)
        and close(all_2024["installed_capacity_share_pct"], 41.12426036)
        and close(common_2005["installed_capacity_share_pct"], 29.91803279)
        and close(common_2024["installed_capacity_share_pct"], 32.10382514)
        and close(episode_2005["installed_capacity_share_pct"], 30.53097345)
        and close(episode_2024["installed_capacity_share_pct"], 31.41592920)
        and close(only_2005["installed_capacity_share_pct"], 11.26279863)
        and close(only_2024["installed_capacity_share_pct"], 64.53900709),
        (
            "All-record installed-capacity prevalence changes by "
            f"{all_2024['installed_capacity_share_pct'] - all_2005['installed_capacity_share_pct']:.4f} "
            "points; endpoint-common/same-episode changes are "
            f"{common_2024['installed_capacity_share_pct'] - common_2005['installed_capacity_share_pct']:.4f}/"
            f"{episode_2024['installed_capacity_share_pct'] - episode_2005['installed_capacity_share_pct']:.4f} points."
        ),
    )
    # Exact entry/exit split of the all-record change (Melitz and Polanec, 2015),
    # recomputed here from the endpoint groups rather than read from stage 09.
    share = "installed_capacity_share_pct"
    composition_within = common_2024[share] - common_2005[share]
    composition_entry = (
        only_2024["lineages"] / all_2024["lineages"] * (only_2024[share] - common_2024[share])
    )
    composition_exit = (
        only_2005["lineages"] / all_2005["lineages"] * (common_2005[share] - only_2005[share])
    )
    composition_total = all_2024[share] - all_2005[share]
    assert_evidence(
        "fleet_composition_decomposition",
        close(composition_within + composition_entry + composition_exit, composition_total, 1e-9)
        and int(common_2005["lineages"]) + int(only_2005["lineages"]) == int(all_2005["lineages"])
        and int(common_2024["lineages"]) + int(only_2024["lineages"]) == int(all_2024["lineages"]),
        (
            f"Continuing {composition_within:.2f} + appearing {composition_entry:.2f} + "
            f"disappearing {composition_exit:.2f} = {composition_total:.2f} points."
        ),
    )
    assert_evidence(
        "fleet_manifest_sync",
        close(
            fleet_meta["fy2024_facility_participation_pct"],
            fy2024["facility_participation_pct"],
        )
        and close(
            fleet_meta["fy2024_throughput_coverage_pct"],
            fy2024["throughput_coverage_pct"],
        )
        and close(
            fleet_meta["fy2024_active_positive_output_facility_share_pct"],
            fy2024["active_positive_output_facility_share_pct"],
        )
        and close(
            fleet_meta["fy2024_active_installed_generation_facility_share_pct"],
            fy2024["active_installed_generation_facility_share_pct"],
        )
        and close(
            fleet_meta["fy2024_positive_output_facility_share_pct"],
            fy2024["positive_output_facility_share_pct"],
        )
        and close(
            fleet_meta["fy2024_installed_design_capacity_share_pct"],
            fy2024["installed_design_capacity_share_pct"],
        ),
        "FY2024 fleet CSV and stage manifest headline metrics agree.",
    )

    # Firth adoption evidence.
    transition = pd.read_csv(OUTPUT_DIR / "figure2_transition_effects.csv")
    adoption_meta = manifests["05a_power_adoption"]["metadata"]
    model_names = transition["model"].drop_duplicates().tolist()
    broad_name = "Broad exact-year risk frame"
    prior_name = "Prior-operation risk frame"
    continuity_name = "Same-asset-episode continuity sensitivity"
    identity_certain_name = "Identity-certain-lineage sensitivity"
    broad = transition[transition["model"].eq(broad_name)]
    prior = transition[transition["model"].eq(prior_name)]
    continuity = transition[transition["model"].eq(continuity_name)]
    identity_certain = transition[
        transition["model"].eq(identity_certain_name)
    ]
    if broad.empty or prior.empty or continuity.empty or identity_certain.empty:
        raise ValueError(f"Unexpected adoption model labels: {model_names}")
    broad_capacity = broad[broad["term"].eq("log_processing_capacity")].iloc[0]
    prior_capacity = prior[prior["term"].eq("log_processing_capacity")].iloc[0]
    broad_rows = int(broad["observations"].iloc[0])
    broad_sites = int(broad["sites"].iloc[0])
    broad_events = int(broad["events"].iloc[0])
    prior_rows = int(prior["observations"].iloc[0])
    prior_sites = int(prior["sites"].iloc[0])
    prior_events = int(prior["events"].iloc[0])
    continuity_rows = int(continuity["observations"].iloc[0])
    continuity_sites = int(continuity["sites"].iloc[0])
    continuity_events = int(continuity["events"].iloc[0])
    identity_certain_rows = int(identity_certain["observations"].iloc[0])
    identity_certain_sites = int(identity_certain["sites"].iloc[0])
    identity_certain_events = int(identity_certain["events"].iloc[0])
    capacity_or_300_vs_100 = math.exp(
        float(broad_capacity["coefficient"]) * math.log(2.0)
    )
    prior_capacity_or_300_vs_100 = math.exp(
        float(prior_capacity["coefficient"]) * math.log(2.0)
    )
    bootstrap = pd.read_csv(OUTPUT_DIR / "adoption_bootstrap_coefficients.csv")
    bootstrap_counts = bootstrap.groupby("model")["repetition"].nunique().to_dict()
    pathways = pd.read_csv(OUTPUT_DIR / "adoption_pathway_audit.csv")
    pathway_counts = pathways["pathway_category"].value_counts().to_dict()
    bridge = pd.read_csv(OUTPUT_DIR / "post_adoption_bridge.csv")
    trajectories = pd.read_csv(OUTPUT_DIR / "post_adoption_trajectories.csv")
    exact_pathway_events = int(pathways["exact_one_year_lag"].fillna(False).astype(bool).sum())
    adoption_frame = build_adoption_frame(identified)
    exact_frame = build_adoption_model_frame(
        identified,
        adoption_frame,
        exact_year_only=True,
    )
    quartile_labels = ["Q1 smallest", "Q2", "Q3", "Q4 largest"]
    exact_frame["capacity_quartile"] = pd.qcut(
        exact_frame["lag_capacity_t_day"],
        4,
        labels=quartile_labels,
        duplicates="drop",
    )
    quartile_counts = (
        exact_frame.groupby("capacity_quartile", observed=True)
        .agg(
            risk_rows=("adopt_power_this_year", "size"),
            events=("adopt_power_this_year", "sum"),
        )
        .astype(int)
        .to_dict(orient="index")
    )
    assert_evidence(
        "adoption_capacity_quartile_counts",
        set(quartile_counts) == set(quartile_labels)
        and sum(item["risk_rows"] for item in quartile_counts.values()) == broad_rows
        and sum(item["events"] for item in quartile_counts.values()) == broad_events,
        f"Exact-frame capacity-quartile rows/events: {quartile_counts}",
    )
    assert_evidence(
        "firth_method_and_sample_sync",
        "Firth" in adoption_meta["bias_reduction"]
        and broad_rows == int(adoption_meta["exact_model_rows"])
        and broad_sites == int(adoption_meta["exact_model_sites"])
        and broad_events == int(adoption_meta["exact_model_events"])
        and prior_rows == int(adoption_meta["prior_operation_rows"])
        and prior_sites == int(adoption_meta["prior_operation_sites"])
        and prior_events == int(adoption_meta["prior_operation_events"])
        and continuity_rows == int(adoption_meta["same_episode_continuity_rows"])
        and continuity_sites == int(adoption_meta["same_episode_continuity_sites"])
        and continuity_events == int(adoption_meta["same_episode_continuity_events"])
        and identity_certain_rows == int(adoption_meta["identity_certain_rows"])
        and identity_certain_sites == int(adoption_meta["identity_certain_sites"])
        and identity_certain_events == int(adoption_meta["identity_certain_events"])
        and int(adoption_meta["uncertain_identity_lineages"])
        == identity_values["uncertain_lineages"],
        (
            f"Firth samples are {broad_rows}/{broad_sites}/{broad_events} broad and "
            f"{prior_rows}/{prior_sites}/{prior_events} prior-operation and "
            f"{continuity_rows}/{continuity_sites}/{continuity_events} same-episode "
            f"and {identity_certain_rows}/{identity_certain_sites}/"
            f"{identity_certain_events} identity-certain rows/lineages/events."
        ),
    )
    adoption_config = manifests["05a_power_adoption"]["analysis_config"]
    assert_evidence(
        "adoption_estimand_configuration",
        bool(adoption_config.get("adoption_exact_lag_requires_same_stable_lineage"))
        and bool(adoption_config.get("adoption_primary_allows_asset_episode_change"))
        and bool(
            adoption_config.get(
                "adoption_continuity_sensitivity_requires_same_asset_episode"
            )
        )
        and broad_rows - continuity_rows
        == int(adoption_meta["cross_episode_exact_rows"])
        and broad_events - continuity_events
        == int(adoption_meta["cross_episode_exact_events"]),
        (
            "Primary entry is broad administrative-lineage entry; same-episode "
            f"sensitivity excludes {broad_rows - continuity_rows} rows and "
            f"{broad_events - continuity_events} events."
        ),
    )
    convergence = adoption_meta.get("model_convergence", {})
    assert_evidence(
        "firth_convergence",
        set(convergence)
        == {
            "broad",
            "prior_operation",
            "same_episode_continuity",
            "identity_certain",
        }
        and all(bool(item.get("converged")) for item in convergence.values()),
        f"Firth convergence metadata: {convergence}",
    )
    assert_evidence(
        "firth_estimates_finite",
        len(transition) == 4 * len(ADOPTION_FOCAL_TERMS)
        and np.isfinite(
            transition[
                [
                    "coefficient",
                    "standard_error_model_based",
                    "bootstrap_ci_low",
                    "bootstrap_ci_high",
                ]
            ].to_numpy(float)
        ).all(),
        (
            f"All {len(transition)} focal Firth estimates and uncertainty fields are finite."
        ),
    )
    joint_tests = adoption_meta.get("joint_age_tests", {})
    assert_evidence(
        "cluster_bootstrap_joint_tests",
        set(joint_tests)
        == {
            "broad_cluster_bootstrap_covariance",
            "prior_operation_cluster_bootstrap_covariance",
            "same_episode_cluster_bootstrap_covariance",
            "identity_certain_cluster_bootstrap_covariance",
            "broad_model_based",
            "prior_operation_model_based",
            "same_episode_model_based",
            "identity_certain_model_based",
        }
        and all(
            len(values) == 4
            and int(values[3]) == int(adoption_meta["bootstrap_repetitions"])
            and np.isfinite(np.asarray(values, dtype=float)).all()
            for key, values in joint_tests.items()
            if "cluster_bootstrap" in key
        ),
        (
            f"Cluster-bootstrap joint tests: {joint_tests}"
        ),
    )
    assert_evidence(
        "cluster_bootstrap_sync",
        set(bootstrap_counts)
        == {
            "broad",
            "prior_operation",
            "same_episode_continuity",
            "identity_certain",
        }
        and set(bootstrap_counts.values())
        == {int(adoption_meta["bootstrap_repetitions"])}
        and bootstrap["converged"].fillna(False).astype(bool).all()
        and np.isfinite(bootstrap[ADOPTION_FOCAL_TERMS].to_numpy(float)).all(),
        f"Stable-lineage bootstrap repetitions by model: {bootstrap_counts}",
    )
    assert_evidence(
        "pathway_and_bridge_sync",
        pathway_counts == adoption_meta["pathway_counts"]
        and len(pathways) == int(adoption_meta["descriptive_events"])
        and len(bridge) == int(adoption_meta["post_entry"]["exact_events"])
        and exact_pathway_events == len(bridge),
        (
            f"Pathway events: {len(pathways)} descriptive, {exact_pathway_events} exact; "
            f"bridge rows: {len(bridge)}."
        ),
    )
    event_time_one = adoption_meta["post_entry"].get("event_time_one", {})
    trajectory_sync = True
    for row in trajectories.loc[trajectories["event_time"].eq(1)].to_dict(
        orient="records"
    ):
        key = (
            "all"
            if row["series"] == "All exact-year entrants"
            else str(row["pathway_category"])
        )
        recorded = event_time_one.get(key, {})
        trajectory_sync &= (
            int(recorded.get("rows", -1)) == int(row["rows"])
            and int(recorded.get("events", -1)) == int(row["events"])
            and close(recorded.get("mean_gross_mwh_t", math.nan), row["mean_gross_mwh_t"])
            and close(
                recorded.get("mean_gross_rank_pct", math.nan),
                row["mean_gross_rank_pct"],
            )
            and close(
                recorded.get("mean_design_rank_pct", math.nan),
                row["mean_design_rank_pct"],
            )
            and close(
                recorded.get("mean_capacity_factor_rank_pct", math.nan),
                row["mean_capacity_factor_rank_pct"],
            )
        )
    assert_evidence(
        "post_entry_trajectory_sync",
        trajectory_sync and len(event_time_one) == 4,
        "Event-time-one pathway rows and component ranks match adoption metadata.",
    )

    # Generator design and operating components.
    components = pd.read_csv(OUTPUT_DIR / "generator_component_results.csv")
    regression_meta = manifests["05_panel_regression"]["metadata"]
    diagnostic = parse_diagnostic_table(OUTPUT_DIR / "regression_results.md")
    regression_report_text = (OUTPUT_DIR / "regression_results.md").read_text(
        encoding="utf-8"
    )
    diagnostic_r2_match = re.search(
        r"R-squared (?:rises|changes) from ([0-9.]+) to ([0-9.]+)",
        regression_report_text,
    )
    if diagnostic_r2_match is None:
        raise ValueError("Regression report is missing the diagnostic R-squared change")
    report_legacy_r2, report_sizing_r2 = map(
        float, diagnostic_r2_match.groups()
    )
    design = components[components["model"].eq("design_intensity")]
    cohort_design = design[design["term"].str.startswith("cohort_")]
    design_rows = int(design["observations"].iloc[0])
    age_diagnostic = diagnostic["facility_age_years"]
    utilization_diagnostic = diagnostic["capacity_utilization_raw"]
    sizing_diagnostic = diagnostic["log_generator_design_intensity"]
    assert_evidence(
        "component_sample_sync",
        design_rows == int(regression_meta["engineering_valid_rows"])
        and components["observations"].nunique() == 1
        and len(components) == int(regression_meta["component_result_rows"]),
        (
            f"Component output has {len(components)} terms on {design_rows} "
            f"engineering-valid rows and {regression_meta['stable_sites']} stable administrative lineages."
        ),
    )
    assert_evidence(
        "component_estimates_finite",
        set(components["model"])
        == {"design_intensity", "capacity_factor"}
        and len(cohort_design) == 3
        and np.isfinite(
            components[
                [
                    "coefficient",
                    "standard_error",
                    "ci_low",
                    "ci_high",
                    "p_value",
                    "r_squared",
                ]
            ].to_numpy(float)
        ).all(),
        "All component-model focal estimates and uncertainty fields are finite.",
    )
    diagnostic_meta = regression_meta.get("diagnostic_terms", {})
    diagnostic_sync = set(diagnostic_meta) == set(diagnostic)
    for term, values in diagnostic.items():
        recorded = diagnostic_meta.get(term, {})
        for key, value in values.items():
            recorded_value = recorded.get(key)
            if math.isnan(value):
                diagnostic_sync &= recorded_value is None
            else:
                diagnostic_sync &= recorded_value is not None and close(
                    recorded_value, value, 1e-4
                )
    assert_evidence(
        "diagnostic_manifest_sync",
        diagnostic_sync
        and close(regression_meta["legacy_rsquared"], report_legacy_r2, 1e-4)
        and close(regression_meta["sizing_adjusted_rsquared"], report_sizing_r2, 1e-4),
        (
            "Generated diagnostic coefficients and p-values match the stage manifest "
            f"for {len(diagnostic)} terms."
        ),
    )

    # Major-revision sparse-entry and raw-quantity evidence.
    revised = pd.read_csv(OUTPUT_DIR / "revised_entry_results.csv")
    revised_bootstrap = pd.read_csv(OUTPUT_DIR / "revised_entry_bootstrap.csv")
    revised_influence = pd.read_csv(OUTPUT_DIR / "revised_entry_influence.csv")
    revised_robustness = pd.read_csv(OUTPUT_DIR / "revised_entry_robustness.csv")
    standardized_risk = pd.read_csv(OUTPUT_DIR / "entry_standardized_risk.csv")
    capacity_support = pd.read_csv(OUTPUT_DIR / "entry_capacity_support.csv")
    entry_design = pd.read_csv(OUTPUT_DIR / "entry_design_diagnostics.csv")
    specification_summary = pd.read_csv(
        OUTPUT_DIR / "entry_specification_summary.csv"
    )
    sample_flow = pd.read_csv(OUTPUT_DIR / "entry_sample_flow.csv")
    state_audit = pd.read_csv(OUTPUT_DIR / "entry_state_audit.csv").set_index(
        "metric"
    )["value"]
    event_composition = pd.read_csv(OUTPUT_DIR / "adoption_event_composition.csv")
    raw_quantities = pd.read_csv(OUTPUT_DIR / "raw_quantity_component_results.csv")
    component_decomposition = pd.read_csv(
        OUTPUT_DIR / "common_control_component_decomposition.csv"
    )
    adjusted_components = pd.read_csv(OUTPUT_DIR / "figure3_adjusted_components.csv")
    revision_meta = manifests["05b_scientific_revision"]["metadata"]
    revised_models = set(revised["model"])
    revised_repetitions = revised_bootstrap.groupby("model")["repetition"].nunique()
    broad_revised = revised[revised["model"].eq("Broad reduced-DF frame")]
    broad_scale = broad_revised[
        broad_revised["term"].eq("log_processing_capacity")
    ].iloc[0]
    broad_age = broad_revised[broad_revised["term"].eq("age_per_10y")].iloc[0]
    scale_or = math.exp(float(broad_scale["coefficient"]) * math.log(2.0))
    scale_or_ci = (
        math.exp(float(broad_scale["bootstrap_ci_low"]) * math.log(2.0)),
        math.exp(float(broad_scale["bootstrap_ci_high"]) * math.log(2.0)),
    )
    influence_range = (
        float(revised_influence["odds_ratio_300_vs_100"].min()),
        float(revised_influence["odds_ratio_300_vs_100"].max()),
    )
    functional_form = revised_robustness[
        revised_robustness["check_type"].eq("functional_form")
    ]
    geographic_deletion = revised_robustness[
        revised_robustness["check_type"].eq("geographic_deletion")
    ]
    reporting_state = revised_robustness[
        revised_robustness["check_type"].eq("reporting_state")
    ]
    functional_form_range = (
        float(functional_form["odds_ratio_300_vs_100"].min()),
        float(functional_form["odds_ratio_300_vs_100"].max()),
    )
    geographic_range = (
        float(geographic_deletion["odds_ratio_300_vs_100"].min()),
        float(geographic_deletion["odds_ratio_300_vs_100"].max()),
    )
    standardized_probabilities = standardized_risk[
        standardized_risk["estimand"].eq("standardized_annual_probability")
    ].set_index("capacity_t_day")
    standardized_difference = standardized_risk[
        standardized_risk["estimand"].eq(
            "standardized_annual_probability_difference_300_minus_100"
        )
    ]
    legacy_summary = specification_summary[
        specification_summary["specification"].eq(
            "Flexible era/duration Firth sensitivity"
        )
    ]
    pathway_counts_revised = event_composition["pathway_category"].value_counts().to_dict()
    assert_evidence(
        "revised_entry_model_sync",
        revised_models
        == {
            "Broad reduced-DF frame",
            "Prior-operation reduced-DF frame",
            "Same-episode reduced-DF frame",
            "Identity-certain reduced-DF frame",
        }
        and revised.groupby("model").size().eq(4).all()
        and revised_repetitions.eq(1999).all()
        and revised_bootstrap["converged"].fillna(False).astype(bool).all()
        and int(revision_meta["bootstrap_repetitions"]) == 1999,
        (
            f"Reduced-DF frames: {sorted(revised_models)}; bootstrap repetitions: "
            f"{revised_repetitions.to_dict()}."
        ),
    )
    assert_evidence(
        "revised_event_composition_and_influence",
        pathway_counts_revised
        == {"Continuity-lineage entry": 24, "Rebuild/replacement-like entry": 11}
        and len(revised_influence) == 70
        and revised_influence["converged"].fillna(False).astype(bool).all()
        and influence_range[0] > 6.0
        and influence_range[1] < 7.5,
        (
            f"Modeled event pathways: {pathway_counts_revised}; event-attack scale OR "
            f"range {influence_range[0]:.4f}-{influence_range[1]:.4f}."
        ),
    )
    robustness_meta = revision_meta["entry_robustness"]
    assert_evidence(
        "revised_entry_functional_form_and_geographic_robustness",
        len(functional_form) == 2
        and len(geographic_deletion)
        == int(event_composition["prefecture"].nunique())
        and revised_robustness["converged"].fillna(False).astype(bool).all()
        and functional_form["ci_low_model_based"].gt(1).all()
        and geographic_deletion["odds_ratio_300_vs_100"].gt(1).all()
        and close(
            functional_form_range[0],
            robustness_meta["functional_form_scale_or_min"],
        )
        and close(
            functional_form_range[1],
            robustness_meta["functional_form_scale_or_max"],
        )
        and close(
            geographic_range[0],
            robustness_meta["geographic_deletion_scale_or_min"],
        )
        and close(
            geographic_range[1],
            robustness_meta["geographic_deletion_scale_or_max"],
        ),
        (
            f"Alternative-form scale OR range {functional_form_range[0]:.4f}-"
            f"{functional_form_range[1]:.4f}; leave-one-prefecture range "
            f"{geographic_range[0]:.4f}-{geographic_range[1]:.4f} across "
            f"{len(geographic_deletion)} event prefectures."
        ),
    )
    assert_evidence(
        "entry_reporting_state_audit",
        int(state_audit["positive_output_without_positive_capacity_rows"]) == 49
        and int(state_audit["positive_output_without_positive_capacity_lineages"])
        == 6
        and int(state_audit["modeled_events_prior_year_positive_output"]) == 0
        and len(reporting_state) == 1
        and int(reporting_state.iloc[0]["events"])
        == int(state_audit["strict_two_prior_year_events"])
        and float(reporting_state.iloc[0]["ci_low_model_based"]) > 1,
        (
            f"Positive-output rows without positive reported capacity: "
            f"{int(state_audit['positive_output_without_positive_capacity_rows'])} "
            f"across {int(state_audit['positive_output_without_positive_capacity_lineages'])} "
            f"lineages; strict state frame retains "
            f"{int(state_audit['strict_two_prior_year_rows']):,}/"
            f"{int(state_audit['strict_two_prior_year_lineages']):,}/"
            f"{int(state_audit['strict_two_prior_year_events'])} rows/lineages/events."
        ),
    )
    standardized_meta = revision_meta["entry_standardized_risk"]
    assert_evidence(
        "entry_standardized_absolute_risk",
        set(standardized_probabilities.index.astype(int))
        == {24, 60, 100, 120, 300}
        and len(standardized_difference) == 1
        and standardized_probabilities.loc[
            300.0, "events_per_1000_facility_years"
        ]
        > standardized_probabilities.loc[
            100.0, "events_per_1000_facility_years"
        ]
        and standardized_probabilities["bootstrap_repetitions"].eq(1999).all()
        and int(standardized_difference.iloc[0]["bootstrap_repetitions"]) == 1999
        and close(
            standardized_probabilities.loc[
                100.0, "events_per_1000_facility_years"
            ],
            standardized_meta[
                "standardized_annual_probability_100_t_day"
            ]["events_per_1000_facility_years"],
        )
        and close(
            standardized_probabilities.loc[
                300.0, "events_per_1000_facility_years"
            ],
            standardized_meta[
                "standardized_annual_probability_300_t_day"
            ]["events_per_1000_facility_years"],
        ),
        (
            "Standardized annual entries per 1,000 facility-years at 100/300 "
            f"t/day: {standardized_probabilities.loc[100.0, 'events_per_1000_facility_years']:.4f}/"
            f"{standardized_probabilities.loc[300.0, 'events_per_1000_facility_years']:.4f}."
        ),
    )
    support_300 = capacity_support[
        capacity_support["capacity_t_day"].eq(300)
    ].iloc[0]
    support_levels = set(capacity_support["capacity_t_day"].astype(int))
    support_risk_match = capacity_support.merge(
        standardized_probabilities[
            [
                "events_per_1000_facility_years",
                "bootstrap_ci_low_per_1000",
                "bootstrap_ci_high_per_1000",
            ]
        ],
        left_on="capacity_t_day",
        right_index=True,
        how="left",
        validate="one_to_one",
        suffixes=("_support", "_risk"),
    )
    assert_evidence(
        "entry_capacity_support",
        support_levels == {24, 60, 100, 120, 300}
        and len(capacity_support) == 5
        and int(support_300["risk_rows_at_or_above"]) == 315
        and int(support_300["modeled_events_at_or_above"]) == 4
        and 98.5 < float(support_300["empirical_percentile_pct"]) < 99.5
        and np.allclose(
            support_risk_match["standardized_events_per_1000"],
            support_risk_match["events_per_1000_facility_years"],
        )
        and close(
            capacity_support.loc[
                capacity_support["capacity_t_day"].eq(24),
                "standardized_events_per_1000",
            ].iloc[0],
            0.682403,
            1e-4,
        )
        and close(
            capacity_support.loc[
                capacity_support["capacity_t_day"].eq(60),
                "standardized_events_per_1000",
            ].iloc[0],
            1.373724,
            1e-4,
        )
        and close(
            capacity_support.loc[
                capacity_support["capacity_t_day"].eq(120),
                "standardized_events_per_1000",
            ].iloc[0],
            3.287146,
            1e-4,
        ),
        (
            f"Capacity support levels {sorted(support_levels)}; 300 t/day is at "
            f"the {support_300['empirical_percentile_pct']:.2f}th empirical percentile "
            f"with {int(support_300['risk_rows_at_or_above'])} risk rows and "
            f"{int(support_300['modeled_events_at_or_above'])} events at or above it."
        ),
    )
    entry_design_index = entry_design.set_index("term")
    calendar_elapsed_correlation = float(
        entry_design_index.loc[
            "calendar_per_5y", "correlation_with_log_elapsed_risk"
        ]
    )
    assert_evidence(
        "entry_design_collinearity",
        set(entry_design_index.index)
        == {
            "age_per_10y",
            "log_processing_capacity",
            "calendar_per_5y",
            "log_elapsed_risk",
        }
        and 0.90 < calendar_elapsed_correlation < 0.92
        and float(
            entry_design_index.loc[
                "calendar_per_5y", "variance_inflation_factor"
            ]
        )
        > 5
        and float(
            entry_design_index.loc[
                "log_elapsed_risk", "variance_inflation_factor"
            ]
        )
        > 5
        and float(
            entry_design_index.loc[
                "log_processing_capacity", "variance_inflation_factor"
            ]
        )
        < 1.2,
        (
            f"Calendar/elapsed-risk correlation is {calendar_elapsed_correlation:.4f}; "
            "VIFs for calendar, elapsed risk, and processing scale are "
            f"{entry_design_index.loc['calendar_per_5y', 'variance_inflation_factor']:.3f}/"
            f"{entry_design_index.loc['log_elapsed_risk', 'variance_inflation_factor']:.3f}/"
            f"{entry_design_index.loc['log_processing_capacity', 'variance_inflation_factor']:.3f}."
        ),
    )
    assert_evidence(
        "entry_specification_and_sample_flow",
        len(legacy_summary) == 1
        and close(
            float(legacy_summary.iloc[0]["odds_ratio_300_vs_100"]),
            capacity_or_300_vs_100,
        )
        and len(specification_summary) == 11
        and sample_flow["stage"].nunique() == 5
        and int(
            sample_flow.loc[
                sample_flow["stage"].eq(
                    "Left-censored: positive capacity in first observed year"
                ),
                "lineages",
            ].iloc[0]
        )
        == 467
        and int(
            sample_flow.loc[
                sample_flow["stage"].eq("Exact-year complete-covariate model"),
                "events",
            ].iloc[0]
        )
        == 35,
        (
            f"Consolidated specifications: {len(specification_summary)} rows; "
            "sample flow exposes 467 left-censored lineages and 35 primary events."
        ),
    )
    assert_evidence(
        "frozen_primary_not_legacy_sensitivity",
        close(
            scale_or,
            revision_meta["entry_models"]["Broad reduced-DF frame"][
                "scale_contrast"
            ]["odds_ratio_300_vs_100"],
        )
        and not close(scale_or, capacity_or_300_vs_100, 1e-3),
        (
            f"Frozen five-parameter primary OR is {scale_or:.4f}; the earlier "
            f"higher-dimensional sensitivity OR is {capacity_or_300_vs_100:.4f}."
        ),
    )
    installed_rows = raw_quantities[
        raw_quantities["outcome"].eq("log_installed_capacity_kw")
    ]
    assert_evidence(
        "raw_quantity_component_sync",
        len(installed_rows) == 4
        and set(adjusted_components["component"])
        == {"Installed electrical capacity", "Electrical capacity factor"}
        and raw_quantities["observations"].eq(design_rows).all()
        and raw_quantities["lineages"].eq(int(regression_meta["stable_sites"])).all(),
        (
            f"Raw quantity results have {len(raw_quantities)} focal rows and adjusted "
            f"component contrasts have {len(adjusted_components)} rows."
        ),
    )
    primary_decomposition = component_decomposition[
        component_decomposition["sample"].eq("Primary engineering frame")
    ].set_index("cohort")
    stable_decomposition = component_decomposition[
        component_decomposition["sample"].eq("Stable-cohort sensitivity")
    ]
    assert_evidence(
        "common_control_component_identity",
        len(component_decomposition) == 6
        and component_decomposition["identity_error"].abs().max() < 1e-10
        and int(primary_decomposition["observations"].iloc[0]) == 6511
        and int(primary_decomposition["lineages"].iloc[0]) == 493
        and stable_decomposition["observations"].eq(6291).all()
        and stable_decomposition["lineages"].eq(479).all()
        and close(
            primary_decomposition.loc["Before 1990", "log_design_component"],
            -1.564687,
            1e-4,
        )
        and close(
            primary_decomposition.loc[
                "Before 1990", "log_capacity_factor_component"
            ],
            0.015859,
            1e-4,
        )
        and close(
            primary_decomposition.loc[
                "Before 1990", "negative_log_utilization_component"
            ],
            0.298934,
            1e-4,
        ),
        (
            "Common-control cohort components sum to direct log gross-intensity "
            f"differences with maximum error {component_decomposition['identity_error'].abs().max():.3e}; "
            "the stable-cohort sensitivity retains 6,291 rows across 479 lineages."
        ),
    )

    metrics = {
        "python_versions": python_versions,
        "provenance": {
            "configured_years": int(configured_years),
            "present_workbooks": int(len(present_raw)),
            "total_bytes": int(pd.to_numeric(present_raw["byte_size"]).sum()),
        },
        "identity": identity_values,
        "fleet": {
            "facilities": int(fy2024["facilities"]),
            "installed_facilities": int(fy2024["installed_generation_facilities"]),
            "facility_participation_pct": float(fy2024["facility_participation_pct"]),
            "positive_throughput_facilities": int(
                fy2024["positive_throughput_facilities"]
            ),
            "active_positive_output_facility_share_pct": float(
                fy2024["active_positive_output_facility_share_pct"]
            ),
            "active_installed_generation_facility_share_pct": float(
                fy2024["active_installed_generation_facility_share_pct"]
            ),
            "positive_output_facility_share_pct": float(
                fy2024["positive_output_facility_share_pct"]
            ),
            "throughput_coverage_pct": float(fy2024["throughput_coverage_pct"]),
            "installed_design_capacity_share_pct": float(
                fy2024["installed_design_capacity_share_pct"]
            ),
            "engineering_valid_throughput_coverage_pct": float(
                fy2024["engineering_valid_throughput_coverage_pct"]
            ),
            "conditional_valid_gross_mwh_t": float(
                fy2024["conditional_valid_gross_mwh_t"]
            ),
            "fleet_valid_gross_mwh_t": float(fy2024["fleet_valid_gross_mwh_t"]),
            "all_record_endpoint_change_pct_points": float(
                all_2024["installed_capacity_share_pct"]
                - all_2005["installed_capacity_share_pct"]
            ),
            "endpoint_common_lineages": int(common_2024["lineages"]),
            "endpoint_common_change_pct_points": float(
                common_2024["installed_capacity_share_pct"]
                - common_2005["installed_capacity_share_pct"]
            ),
            "same_episode_endpoint_lineages": int(episode_2024["lineages"]),
            "same_episode_endpoint_change_pct_points": float(
                episode_2024["installed_capacity_share_pct"]
                - episode_2005["installed_capacity_share_pct"]
            ),
            "fy2005_only_share_pct": float(
                only_2005["installed_capacity_share_pct"]
            ),
            "fy2024_only_share_pct": float(
                only_2024["installed_capacity_share_pct"]
            ),
            "composition_within_pct_points": float(composition_within),
            "composition_entry_pct_points": float(composition_entry),
            "composition_exit_pct_points": float(composition_exit),
        },
        "adoption": {
            "bias_reduction": adoption_meta["bias_reduction"],
            "bootstrap_repetitions": int(adoption_meta["bootstrap_repetitions"]),
            "broad_rows": broad_rows,
            "broad_sites": broad_sites,
            "broad_events": broad_events,
            "prior_rows": prior_rows,
            "prior_sites": prior_sites,
            "prior_events": prior_events,
            "continuity_rows": continuity_rows,
            "continuity_sites": continuity_sites,
            "continuity_events": continuity_events,
            "identity_certain_rows": identity_certain_rows,
            "identity_certain_sites": identity_certain_sites,
            "identity_certain_events": identity_certain_events,
            "cross_episode_rows": int(adoption_meta["cross_episode_exact_rows"]),
            "cross_episode_events": int(
                adoption_meta["cross_episode_exact_events"]
            ),
            "descriptive_events": int(len(pathways)),
            "exact_observed_events": int(len(bridge)),
            "broad_capacity_coefficient": float(broad_capacity["coefficient"]),
            "prior_capacity_coefficient": float(prior_capacity["coefficient"]),
            "capacity_or_300_vs_100": capacity_or_300_vs_100,
            "prior_capacity_or_300_vs_100": prior_capacity_or_300_vs_100,
            "broad_age_joint_p_value": float(
                joint_tests["broad_cluster_bootstrap_covariance"][2]
            ),
            "prior_age_joint_p_value": float(
                joint_tests["prior_operation_cluster_bootstrap_covariance"][2]
            ),
            "continuity_age_joint_p_value": float(
                joint_tests["same_episode_cluster_bootstrap_covariance"][2]
            ),
            "identity_certain_age_joint_p_value": float(
                joint_tests["identity_certain_cluster_bootstrap_covariance"][2]
            ),
            "pathway_counts": pathway_counts,
            "capacity_quartile_counts": quartile_counts,
            "event_time_one": adoption_meta["post_entry"]["event_time_one"],
        },
        "components": {
            "rows": design_rows,
            "stable_sites": int(regression_meta["stable_sites"]),
            "design_r_squared": float(regression_meta["design_model"]["rsquared"]),
            "capacity_factor_r_squared": float(
                regression_meta["capacity_factor_model"]["rsquared"]
            ),
            "capacity_factor_above_one": int(
                revision_meta["capacity_factor_above_one"]
            ),
            "legacy_age_coefficient": age_diagnostic["legacy_coefficient"],
            "legacy_age_p_value": age_diagnostic["legacy_p_value"],
            "sizing_age_coefficient": age_diagnostic["sizing_adjusted_coefficient"],
            "sizing_age_p_value": age_diagnostic["sizing_adjusted_p_value"],
            "sizing_utilization_coefficient": utilization_diagnostic[
                "sizing_adjusted_coefficient"
            ],
            "sizing_utilization_p_value": utilization_diagnostic[
                "sizing_adjusted_p_value"
            ],
            "sizing_coefficient": sizing_diagnostic["sizing_adjusted_coefficient"],
            "legacy_r_squared": float(regression_meta["legacy_rsquared"]),
            "sizing_r_squared": float(regression_meta["sizing_adjusted_rsquared"]),
            "throughput_elasticity": float(
                regression_meta["gross_output_elasticities"]["throughput"]
            ),
            "electrical_capacity_elasticity": float(
                regression_meta["gross_output_elasticities"][
                    "installed_electrical_capacity"
                ]
            ),
            "before_1990_design_coefficient": float(
                cohort_design.loc[
                    cohort_design["term"].eq("cohort_Before 1990"), "coefficient"
                ].iloc[0]
            ),
            "common_control_components": {
                f"{cohort}::{component}": float(primary_decomposition.loc[cohort, component])
                for cohort in primary_decomposition.index
                for component in (
                    "log_design_component",
                    "log_capacity_factor_component",
                    "negative_log_utilization_component",
                    "direct_log_gross_intensity_difference",
                )
            },
            "stable_cohort_rows": int(stable_decomposition["observations"].iloc[0]),
            "stable_cohort_lineages": int(stable_decomposition["lineages"].iloc[0]),
        },
        "revision": {
            "bootstrap_repetitions": 1999,
            "scale_or": scale_or,
            "scale_or_ci_low": scale_or_ci[0],
            "scale_or_ci_high": scale_or_ci[1],
            "broad_age_coefficient": float(broad_age["coefficient"]),
            "broad_age_ci_low": float(broad_age["bootstrap_ci_low"]),
            "broad_age_ci_high": float(broad_age["bootstrap_ci_high"]),
            "influence_or_low": influence_range[0],
            "influence_or_high": influence_range[1],
            "functional_form_or_low": functional_form_range[0],
            "functional_form_or_high": functional_form_range[1],
            "geographic_or_low": geographic_range[0],
            "geographic_or_high": geographic_range[1],
            "event_prefectures": int(len(geographic_deletion)),
            "strict_state_rows": int(state_audit["strict_two_prior_year_rows"]),
            "strict_state_lineages": int(
                state_audit["strict_two_prior_year_lineages"]
            ),
            "strict_state_events": int(state_audit["strict_two_prior_year_events"]),
            "strict_state_or": float(
                reporting_state.iloc[0]["odds_ratio_300_vs_100"]
            ),
            "standardized_risk_100_per_1000": float(
                standardized_probabilities.loc[
                    100.0, "events_per_1000_facility_years"
                ]
            ),
            "standardized_risk_100_ci_low_per_1000": float(
                standardized_probabilities.loc[
                    100.0, "bootstrap_ci_low_per_1000"
                ]
            ),
            "standardized_risk_100_ci_high_per_1000": float(
                standardized_probabilities.loc[
                    100.0, "bootstrap_ci_high_per_1000"
                ]
            ),
            "standardized_risk_300_per_1000": float(
                standardized_probabilities.loc[
                    300.0, "events_per_1000_facility_years"
                ]
            ),
            "standardized_risk_300_ci_low_per_1000": float(
                standardized_probabilities.loc[
                    300.0, "bootstrap_ci_low_per_1000"
                ]
            ),
            "standardized_risk_300_ci_high_per_1000": float(
                standardized_probabilities.loc[
                    300.0, "bootstrap_ci_high_per_1000"
                ]
            ),
            "standardized_risk_difference_per_1000": float(
                standardized_difference.iloc[0]["events_per_1000_facility_years"]
            ),
            "standardized_risk_24_per_1000": float(
                standardized_probabilities.loc[
                    24.0, "events_per_1000_facility_years"
                ]
            ),
            "standardized_risk_60_per_1000": float(
                standardized_probabilities.loc[
                    60.0, "events_per_1000_facility_years"
                ]
            ),
            "standardized_risk_120_per_1000": float(
                standardized_probabilities.loc[
                    120.0, "events_per_1000_facility_years"
                ]
            ),
            "capacity_300_empirical_percentile_pct": float(
                support_300["empirical_percentile_pct"]
            ),
            "capacity_300_risk_rows_at_or_above": int(
                support_300["risk_rows_at_or_above"]
            ),
            "capacity_300_events_at_or_above": int(
                support_300["modeled_events_at_or_above"]
            ),
            "calendar_elapsed_correlation": calendar_elapsed_correlation,
            "calendar_vif": float(
                entry_design_index.loc[
                    "calendar_per_5y", "variance_inflation_factor"
                ]
            ),
            "elapsed_risk_vif": float(
                entry_design_index.loc[
                    "log_elapsed_risk", "variance_inflation_factor"
                ]
            ),
            "processing_scale_vif": float(
                entry_design_index.loc[
                    "log_processing_capacity", "variance_inflation_factor"
                ]
            ),
            "legacy_temporal_or": float(
                legacy_summary.iloc[0]["odds_ratio_300_vs_100"]
            ),
            "legacy_temporal_ci_low": float(legacy_summary.iloc[0]["ci_low"]),
            "legacy_temporal_ci_high": float(legacy_summary.iloc[0]["ci_high"]),
            "ambiguous_capacity_output_rows": int(
                state_audit["positive_output_without_positive_capacity_rows"]
            ),
            "ambiguous_capacity_output_lineages": int(
                state_audit["positive_output_without_positive_capacity_lineages"]
            ),
            "continuity_events": int(pathway_counts_revised["Continuity-lineage entry"]),
            "rebuild_events": int(pathway_counts_revised["Rebuild/replacement-like entry"]),
            "installed_capacity_elasticity": float(
                installed_rows.loc[
                    installed_rows["term"].eq("log_capacity_t_day"), "coefficient"
                ].iloc[0]
            ),
            "adjusted_components": {
                f"{row.component}::{row.cohort}": float(row.percent_difference)
                for row in adjusted_components.itertuples(index=False)
            },
        },
    }
    return metrics, assertions


def normalize_document(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", text)
    normalized = normalized.replace("{,}", ",").replace(r"\%", "%").replace("$-$", "-")
    normalized = normalized.replace("−", "-").replace("–", "-").replace("—", "-")
    return normalized


def number_pattern(value: float | int, decimals: Iterable[int] = ()) -> str:
    if isinstance(value, int) or float(value).is_integer() and not tuple(decimals):
        integer = int(value)
        variants = {str(integer), f"{integer:,}"}
    else:
        variants = set()
        for places in decimals:
            formatted = f"{float(value):.{places}f}"
            variants.add(formatted)
            if formatted.startswith("0."):
                variants.add(formatted[1:])
            if formatted.startswith("-0."):
                variants.add("-." + formatted.split(".", maxsplit=1)[1])
    return rf"(?<![\d.])(?:{'|'.join(re.escape(item) for item in sorted(variants, key=len, reverse=True))})(?!\d)"


def contains_context_number(
    text: str,
    context_pattern: str,
    value: float | int,
    decimals: Iterable[int] = (),
    window: int = 180,
) -> bool:
    number = number_pattern(value, decimals)
    pattern = rf"(?:{context_pattern}).{{0,{window}}}{number}|{number}.{{0,{window}}}(?:{context_pattern})"
    return re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL) is not None


def contains_number(text: str, value: float | int, decimals: Iterable[int] = ()) -> bool:
    return re.search(number_pattern(value, decimals), text) is not None


def add_requirement(
    checks: list[dict[str, Any]],
    check_id: str,
    document_key: str,
    condition: bool,
    expectation: str,
) -> None:
    checks.append(
        {
            "type": "required_claim",
            "id": check_id,
            "document": document_key,
            "path": DOCUMENTS[document_key],
            "passed": bool(condition),
            "detail": expectation,
        }
    )


def assignment_thesis_guards(text: str) -> list[tuple[str, bool, str]]:
    """Check the thesis numbers that no stage manifest records.

    Every expected value is recomputed here from the regression sample or read
    from a generated result table, so a change in either shows up as a failure.
    The thesis uses everyday words (Table 1 there gives the technical terms),
    writes the parts of electricity per tonne as multipliers, and gives
    electricity per tonne in kWh.
    """

    def signed_pct(value: float) -> str:
        return f"{100.0 * math.expm1(value):+.1f}%"

    def interval_cell(estimate: float, low: float, high: float) -> str:
        return f"{signed_pct(estimate)} ({signed_pct(low)} to {signed_pct(high)})"

    def lower(value: float, places: int = 1) -> str:
        return f"{-100.0 * math.expm1(value):.{places}f}%"

    def times(value: float) -> str:
        return f"×{value:.2f}"

    guards: list[tuple[str, bool, str]] = []
    cohorts = ["Before 1990", "1990-1999", "2000-2009"]
    # Prose is matched with line breaks collapsed; table rows keep their lines.
    prose = re.sub(r"\s+", " ", text)

    def table_row(values: list[str]) -> bool:
        pattern = r"\|\s*" + r"\s*\|\s*".join(re.escape(value) for value in values) + r"\s*\|"
        return re.search(pattern, text.replace("**", "")) is not None

    def add(name: str, summary: str, phrases: list[str], rows: Iterable[list[str]] = (), condition: bool = True) -> None:
        rows = list(rows)
        absent = [phrase for phrase in phrases if phrase not in prose]
        absent += [" | ".join(row) for row in rows if not table_row(row)]
        detail = f"{summary}: " + "; ".join([*(" | ".join(row) for row in rows), *phrases])
        if absent:
            detail += f". MISSING: {absent}"
        guards.append((name, bool(condition) and not absent, detail + "."))

    models = pd.read_csv(OUTPUT_DIR / "generator_component_results.csv")
    equal_utilization = models[models["model"].eq("capacity_factor")].set_index("term")
    design = models[models["model"].eq("design_intensity")].set_index("term")
    factor = pd.read_csv(OUTPUT_DIR / "review_capacity_factor_comparison.csv").set_index(["sample", "cohort"])
    starts = pd.read_csv(OUTPUT_DIR / "review_start_year_counts.csv").set_index("measure")
    start = lambda name, column="value": f"{starts.loc[name, column]:.0f}"  # noqa: E731
    robustness = pd.read_csv(OUTPUT_DIR / "review_cohort_gap_robustness.csv")
    by_check = robustness.set_index(["check", "cohort"])
    sample = build_regression_frame()
    size_gap = {cohort: design.loc[f"cohort_{cohort}", ["coefficient", "ci_low", "ci_high"]].astype(float) for cohort in cohorts}

    # Table 5, Figure 2 and Appendix A.3: the three parts as multipliers.
    main = {cohort: by_check.loc[("Primary sample", cohort)] for cohort in cohorts}
    without = {cohort: float(factor.loc[("Without start-year records", cohort), "estimate"]) for cohort in cohorts}
    newest_first = cohorts[::-1]
    part_rows = [
        [times(1.0)] + [times(math.exp(main[cohort][part])) for cohort in newest_first]
        for part in ("generator_size_part", "capacity_factor_part", "utilization_part")
    ]
    part_rows.append(
        [times(1.0)] + [f"{times(math.exp(main[c]['total_gap']))} ({lower(main[c]['total_gap'], 0)} lower)" for c in newest_first]
    )
    part_rows.append([times(1.0)] + [times(math.exp(without[cohort])) for cohort in newest_first])
    oldest = main["Before 1990"]
    steps = [100 * math.exp(value) for value in (
        oldest["generator_size_part"],
        oldest["generator_size_part"] + oldest["capacity_factor_part"],
        oldest["total_gap"],
    )]
    add(
        "assignment_parts_as_multipliers",
        "Table 5 gives each part as a multiplier, and the text walks through the oldest group",
        [
            f"takes 100 down to {steps[0]:.0f}",
            f"the figure stays near {steps[1]:.0f}",
            f"the figure rises to {steps[2]:.0f}",
            f"The result is {100 - steps[2]:.0f}% below 100",
            f"facilities started before 1990 produced {lower(oldest['total_gap'], 0)} less electricity per tonne",
            *(
                "{}, {}, {}, and {}".format(
                    *(times(math.exp(main[c][part])) for part in ("generator_size_part", "capacity_factor_part", "utilization_part", "total_gap"))
                )
                for c in cohorts
            ),
        ],
        part_rows,
        # "In every column, the smaller generator is the largest step."
        all(abs(main[c]["generator_size_part"]) > max(abs(main[c]["capacity_factor_part"]), abs(main[c]["utilization_part"])) for c in cohorts),
    )

    # Appendix Table A.3: generator use on all records and without first-year records.
    use_without = [-100 * math.expm1(without[cohort]) for cohort in cohorts]
    add(
        "assignment_capacity_factor_comparisons",
        "Generator use is compared with and without first-year records",
        [
            f"with and without the {start('start_year_records')} records from first years",
            f"{start('start_year_records_newest_cohort')} of the {start('start_year_records')} first-year records belong to the newest group",
            f"The first column uses {len(sample):,} records and the second "
            f"{factor.loc[('Without start-year records', cohorts[0]), 'records']:,.0f}",
            "only facilities started in 2000-2009 use their generators clearly less than the newest",
            f"Use is then {min(use_without):.0f}% to {max(use_without):.0f}% lower at the older facilities",
            f"Among the {start('same_start_median_generator_size_change_pct', 'of')} histories followed from FY2005 to FY2024 with no "
            "reported rebuild, the median change in generator size is zero",
            f"At {start('same_start_generator_size_changed_5pct_or_more')} of them it changed by 5% or more (Appendix A.4)",
            f"the median rise is {starts.loc['same_start_median_mwh_per_t_change_pct', 'value']:.0f}%",
            f"(correlation {starts.loc['same_start_correlation_mwh_per_t_with_waste', 'value']:.2f})",
            f"In {start('same_start_generator_size_changed_5pct_or_more')} of them it changed by 5% or more, and in "
            f"{start('same_start_generator_size_up_5pct_or_more')} of the {start('same_start_generator_size_changed_5pct_or_more')} it rose",
            f"with {start('newest_start_year_records_fy2005_to_fy2014', 'of')} records, "
            f"{start('newest_start_year_records_fy2005_to_fy2014')} of them from first years",
        ],
        [
            [cohort]
            + [
                interval_cell(*factor.loc[(name, cohort), ["estimate", "ci_low", "ci_high"]])
                for name in ("All records", "Without start-year records")
            ]
            for cohort in cohorts
        ],
        abs(starts.loc["same_start_median_generator_size_change_pct", "value"]) < 0.05
        # The generator-size gap is the larger one in every group, with or without first years.
        and all(abs(row.estimate) < abs(size_gap[row.Index[1]]["coefficient"]) for row in factor.itertuples())
        # On all records only the interval for 2000-2009 excludes zero; without first years the oldest one includes it.
        and all(
            (factor.loc[("All records", cohort), "ci_low"] * factor.loc[("All records", cohort), "ci_high"] > 0) == (cohort == "2000-2009")
            for cohort in cohorts
        )
        and factor.loc[("Without start-year records", "Before 1990"), "ci_high"] > 0
        and factor.loc[("Without start-year records", "1990-1999"), "ci_high"] < 0,
    )

    # Appendix A.2 gives the same comparison with how full the facility runs held fixed.
    cells = [
        interval_cell(*equal_utilization.loc[f"cohort_{cohort}", ["coefficient", "ci_low", "ci_high"]])
        for cohort in cohorts
    ]
    bare = [cell.replace("+", "") for cell in cells]
    add(
        "assignment_equal_utilization_comparison",
        "Appendix A.2 reports generator use at the same level of waste for the size of the facility",
        [
            f"generator use is {bare[0].split(' ')[0]} higher at facilities started before 1990 than at the newest "
            f"(95% CI {bare[0].split('(')[1]}",
            f"It is {bare[1].split(' ')[0]} higher for 1990-1999 ({bare[1].split('(')[1]}",
            f"not clearly different for 2000-2009 ({cells[2].split(' ')[0]}, {cells[2].split('(')[1]}",
        ],
    )

    span = lambda gap: f"{lower(gap['ci_high'])} to {lower(gap['ci_low'])}"  # noqa: E731
    first, second, third = (size_gap[cohort] for cohort in cohorts)
    add(
        "assignment_generator_size_range",
        "Report the adjusted generator-size differences with their intervals",
        [
            f"generators are {lower(first['coefficient'])} smaller for the size of the facility (range {span(first)})",
            f"They are {lower(second['coefficient'])} smaller for 1990-1999 and {lower(third['coefficient'])} smaller for 2000-2009",
            f"generator size is {lower(first['coefficient'])} lower for facilities started before 1990 than for the newest (95% CI "
            f"{span(first)} lower)",
            f"It is {lower(second['coefficient'])} lower for 1990-1999 ({span(second)}) and {lower(third['coefficient'])} lower for "
            f"2000-2009 ({span(third)})",
        ],
    )

    # Appendix Table A.2 medians, the record counts behind them, and the heating-value counts.
    groups = [(cohort, sample[sample["reported_start_year_cohort"].astype(str).eq(cohort)]) for cohort in [*cohorts, "2010 or later"]]
    median_cells = lambda rows: [  # noqa: E731
        f"{len(rows):,}",
        f"{rows['generator_design_intensity_kw_per_t_day'].median():.2f}",
        f"{100 * rows['electrical_capacity_factor'].median():.1f}%",
        f"{100 * rows['capacity_utilization_raw'].median():.1f}%",
        f"{1000 * rows['energy_efficiency_raw_mwh_per_t'].median():.0f}",
    ]
    old_cells, new_cells = median_cells(groups[0][1]), median_cells(groups[-1][1])
    add(
        "assignment_cohort_medians",
        "Appendix Table A.2 reports records and medians for each start period",
        [
            f"{old_cells[4]} kWh per tonne for facilities started before 1990 and {new_cells[4]} kWh for those started in 2010 or later",
            f"at {old_cells[1]} against {new_cells[1]} kW per t/day",
            f"at {round(float(old_cells[2][:-1]))}% against {round(float(new_cells[2][:-1]))}%",
        ],
        [[name, *median_cells(rows)] for name, rows in [*groups, ("All records", sample)]],
    )
    heating = sample["heating_value_mj_kg"]
    zero = int(heating.eq(0).sum())
    outside = int((heating.notna() & ~heating.between(3.0, 25.0)).sum()) - zero
    add(
        "assignment_heating_value_counts",
        "Report blank, zero and out-of-range heating values",
        [
            f"{int(heating.isna().sum())} leave it blank, {zero} report zero, and {outside} report a value outside that range",
            f"the {int(heating.between(3.0, 25.0).sum()):,} records with a reported heating value between 3 and 25",
        ],
    )

    # Appendix Table A.5: generator size is the largest part in every row.
    parts = robustness[["generator_size_part", "capacity_factor_part", "utilization_part"]].abs()
    largest = int(parts["generator_size_part"].gt(parts[["capacity_factor_part", "utilization_part"]].max(axis=1)).sum())
    close = by_check.loc[("Without start-year records", "2000-2009")]
    check_rows = [
        [f"{rows['records'].iloc[0]:,}", f"{rows['lineages'].iloc[0]:,}"]
        + [f"{row.total_gap:.2f} ({row.generator_size_part:.2f})" for row in rows.set_index("cohort").loc[cohorts].itertuples()]
        for _, rows in robustness.groupby("check", sort=False)
    ]
    add(
        "assignment_generator_size_largest_part",
        f"Generator size is the largest part in {largest} of {len(robustness)} rows of Appendix Table A.5",
        [
            "Generator size is the largest part of every gap in ten repeated comparisons",
            "In every cell, generator size is larger than either of the other two parts",
            f"generator size ({close['generator_size_part']:.3f}) and generator use ({close['capacity_factor_part']:.3f}) are close "
            "without first-year records",
        ],
        check_rows,
        largest == len(robustness) == 33,
    )

    # Appendix B.2: the limits and the two alternative sets.
    spec = importlib.util.spec_from_file_location("robustness_stage", Path(__file__).with_name("06_robustness.py"))
    stage_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(stage_module)
    keys = ("gross", "capacity_factor", "utilization", "design_intensity")
    tight, loose = (
        [stage_module.BOUND_SETS[f"{name} engineering bounds"][key] for key in keys] for name in ("Conservative", "Broad")
    )
    limits = lambda pairs: (  # noqa: E731
        f"{1000 * pairs[0][0]:,.0f} to {1000 * pairs[0][1]:,.0f} kWh, {100 * pairs[1][0]:.0f}% to {100 * pairs[1][1]:.0f}%, "
        f"{100 * pairs[2][0]:.0f}% to {100 * pairs[2][1]:.0f}%, and {pairs[3][0]:g} to {pairs[3][1]:g}"
    )
    add(
        "assignment_engineering_bounds",
        "Appendix B.2 states the limits and both alternative sets",
        [
            f"narrower limits ({limits(tight)} kW per t/day)",
            f"wider ones ({limits(loose)})",
            "electricity per tonne: 10 to 800 kWh",
            "generator use: 2% to 120%",
            f"Only {int(sample['electrical_capacity_factor'].gt(1).sum())} of the {len(sample):,} records have generator use above 100%, and "
            f"only {int(sample['capacity_utilization_raw'].gt(1).sum())} are more than 100% full",
            "how full the facility runs: 2% to 120%",
            "generator size: 0.1 to 100 kW per t/day",
        ],
        (),
        sample["energy_efficiency_raw_mwh_per_t"].between(0.01, 0.8).all()
        and sample["electrical_capacity_factor"].between(0.02, 1.2).all()
        and sample["capacity_utilization_raw"].between(0.02, 1.2).all()
        and sample["generator_design_intensity_kw_per_t_day"].between(0.1, 100).all(),
    )

    # Table 6 and Appendix B.5: the national split that joins the two questions.
    split = pd.read_csv(OUTPUT_DIR / "national_link_split.csv")
    bounded = split[split["sample"].eq("Records within bounds")].set_index("quantity")
    every = split[split["sample"].eq("All records with output")].set_index("quantity")
    staying = split[split["sample"].str.startswith("Lineages in both years")].set_index("quantity")
    by_group = pd.read_csv(OUTPUT_DIR / "national_turnover_split.csv").set_index("quantity")
    whole = by_group.loc["mwh_per_t_all_waste"]
    ratio = lambda name: float(bounded.loc[name, "ratio"])  # noqa: E731
    share = lambda name, table=bounded: f"{table.loc[name, 'share_of_log_change_pct']:.1f}%"  # noqa: E731
    percent = lambda name: [f"{100 * bounded.loc[name, year]:.1f}%" for year in ("fy2005", "fy2024")]  # noqa: E731
    kwh = lambda value: f"{1000 * value:.0f}"  # noqa: E731
    national = [kwh(bounded.loc["mwh_per_t_all_waste", year]) for year in ("fy2005", "fy2024")]
    national_rows = [
        [*percent("throughput_coverage"), times(ratio("throughput_coverage"))],
        [*(f"{bounded.loc['generator_size', year]:.2f}" for year in ("fy2005", "fy2024")), times(ratio("generator_size"))],
        [*percent("capacity_factor"), times(ratio("capacity_factor"))],
        [*percent("utilization"), times(ratio("utilization_inverse"))],
        [*national, times(ratio("mwh_per_t_all_waste"))],
    ]
    windows = pd.read_csv(OUTPUT_DIR / "national_split_windows.csv", dtype={"start": str})
    averaged = next(windows[windows["start"].eq("2005-2007")].itertuples(index=False))
    single = windows[windows["start"].isin(["2006", "2007", "2008", "2009", "2010"])].set_index("start")
    labels = {
        "throughput_coverage": "Share of waste handled at generating facilities",
        "generator_size": "Generator size",
        "capacity_factor": "Generator use",
        "utilization_inverse": "Running less full",
    }
    national_rows += [
        [
            label,
            share(name),
            f"{single[f'{name}_share_pct'].min():.1f}% to {single[f'{name}_share_pct'].max():.1f}%",
            f"{getattr(averaged, f'{name}_share_pct'):.1f}%",
        ]
        for name, label in labels.items()
    ]
    joint = single["capacity_factor_share_pct"] + single["utilization_inverse_share_pct"]
    joint_first = bounded.loc[["capacity_factor", "utilization_inverse"], "share_of_log_change_pct"].sum()
    two_main = ratio("throughput_coverage") * ratio("generator_size")
    two_other = ratio("capacity_factor") * ratio("utilization_inverse")
    growth = {"waste": every.loc["throughput_coverage", "ratio"] * every.loc["total_waste_million_t", "ratio"]}
    growth["processing_capacity"] = growth["waste"] * every.loc["utilization_inverse", "ratio"]
    methods = lambda name: "{:.1f}%, {:.1f}%, or {:.1f}%".format(  # noqa: E731
        *(by_group.loc[name, f"turnover_share_{kind}pct"] for kind in ("", "first_year_reference_", "average_reference_"))
    )
    later_use = single.loc[["2007", "2008", "2009", "2010"], "capacity_factor_share_pct"]
    add(
        "assignment_national_split",
        "Table 6, Appendix Table B.4 and their text report the national split",
        [
            f"rose from {national[0]} kWh per tonne of all waste in FY2005 to {national[1]} kWh in FY2024",
            f"fell by {100 * (1 - ratio('total_waste_million_t')):.0f}%, from {bounded.loc['total_waste_million_t', 'fy2005']:.2f} to "
            f"{bounded.loc['total_waste_million_t', 'fy2024']:.2f} million tonnes",
            "Electricity generated grew by about half",
            f"alone would have raised the figure by {100 * (ratio('throughput_coverage') - 1):.0f}%",
            f"alone would have raised it by {100 * (ratio('generator_size') - 1):.0f}%",
            f"Together they raise it by {100 * (two_main - 1):.0f}%",
            f"The other two parts together raise it by {100 * (two_other - 1):.0f}%",
            f"the average generator grew by only {100 * (ratio('mean_generator_kw') - 1):.0f}% in kilowatts, while the average generating "
            "facility became one-fifth smaller",
            f"account for {whole['turnover_share_pct']:.0f}% to {whole['turnover_share_first_year_reference_pct']:.0f}% of it",
            f"Together they could process {100 * (growth['processing_capacity'] - 1):.0f}% more waste per day, but they handled only "
            f"{100 * (growth['waste'] - 1):.0f}% more",
            f"There are {bounded.loc['records', 'fy2005']:.0f} in FY2005 and {bounded.loc['records', 'fy2024']:.0f} in FY2024",
            f"electricity generated rises by {100 * (ratio('gross_generation_gwh') - 1):.0f}%, from "
            f"{bounded.loc['gross_generation_gwh', 'fy2005'] / 1e3:.1f} to {bounded.loc['gross_generation_gwh', 'fy2024'] / 1e3:.1f} billion kWh",
            f"electricity per tonne at generating facilities rises from {kwh(bounded.loc['mwh_per_t_generating', 'fy2005'])} to "
            f"{kwh(bounded.loc['mwh_per_t_generating', 'fy2024'])} kWh",
            f"({every.loc['records', 'fy2005']:.0f} and {every.loc['records', 'fy2024']:.0f}), electricity generated rises by "
            f"{100 * (every.loc['gross_generation_gwh', 'ratio'] - 1):.0f}%, and electricity per tonne of all waste rises from "
            f"{kwh(every.loc['mwh_per_t_all_waste', 'fy2005'])} to {kwh(every.loc['mwh_per_t_all_waste', 'fy2024'])} kWh, or by a factor "
            f"of {every.loc['mwh_per_t_all_waste', 'ratio']:.2f}",
            f"The shares are then {share('throughput_coverage', every)}, {share('generator_size', every)}, "
            f"{share('capacity_factor', every)}, and {share('utilization_inverse', every)}",
            f"their sum is steady: {joint_first:.1f}% from FY2005 and {joint.min():.1f}% to {joint.max():.1f}% from the later years",
            f"{share('capacity_factor')} from FY2005, {single.loc['2006', 'capacity_factor_share_pct']:.1f}% from FY2006, and "
            f"{later_use.min():+.1f}% to {later_use.max():+.1f}% from FY2007-FY2010",
            f"{share('throughput_coverage')} and {share('generator_size')} of the rise in logarithms",
            f"For the national figure it is {methods('mwh_per_t_all_waste')}",
            f"generating facilities it is {methods('throughput_coverage')}, and for generator size {methods('generator_size')}",
            f"facilities gone from the records generated {kwh(whole['fy2005_only'])} kWh in FY2005, and facilities new to them "
            f"{kwh(whole['fy2024_only'])} kWh in FY2024",
            f"rose from {kwh(whole['both_years_fy2005'])} to {kwh(whole['both_years_fy2024'])} kWh, because their waste fell by "
            f"{100 * (1 - staying.loc['total_waste_million_t', 'ratio']):.0f}% while their generation rose by "
            f"{100 * (staying.loc['gross_generation_gwh', 'ratio'] - 1):.0f}%",
        ],
        national_rows,
        round(100 * (1 - ratio("mean_facility_t_day"))) == 20
        and single.loc["2006", "capacity_factor_share_pct"] < 0 < later_use.min()
        and (every["share_of_log_change_pct"] - bounded["share_of_log_change_pct"]).abs().max() < 2
        # The two main parts are the two largest from every starting year.
        and single[["throughput_coverage_share_pct", "generator_size_share_pct"]].min(axis=1).gt(
            single[["capacity_factor_share_pct", "utilization_inverse_share_pct"]].max(axis=1)).all(),
    )

    # Section 4.2 and Appendix B.4: start-year evidence and missed links.
    evidence = pd.read_csv(OUTPUT_DIR / "turnover_start_year_evidence.csv")
    appearing, with_generator, both_years, stopped, _ = evidence.itertuples(index=False)
    counts = pd.read_csv(OUTPUT_DIR / "link_and_turnover_counts.csv").set_index("measure")
    of = lambda measure: tuple(int(value) for value in counts.loc[measure, ["value", "of"]].fillna(0))  # noqa: E731
    count = lambda measure, places=0: f"{counts.loc[measure, 'value']:,.{places}f}"  # noqa: E731
    words = {2: "two", 3: "three", 4: "four", 10: "ten", 11: "Eleven"}
    late, over = of("fy2005_bounded_records_start_after_year")[0], of("fy2005_bounded_records_utilization_above_bound")[0]
    add(
        "assignment_turnover_start_years",
        "Report the start-year evidence, the missed links and the unit errors",
        [
            f"{words[of('impossible_output_records')[0]]} records in FY2008 and FY2019 report electricity about 1,000 times too high",
            f"the total for FY2008 would be {counts.loc['fy2008_generation_gwh_all_entries', 'value'] / 1e3:.0f} billion kWh instead of "
            f"about {counts.loc['fy2008_generation_gwh_possible_entries', 'value'] / 1e3:.0f} billion",
            f"Of the {of('continuing_lost_generator')[0]} facilities that no longer report a generator, "
            f"{of('continuing_lost_generator_idle_in_last_year')[0]} handled no waste in FY2024",
            f"Of the {appearing.total} facilities new to the records, {appearing.count} ({appearing.share_pct:.1f}%) report a start year "
            f"of 2005 or later, including {with_generator.count} of the {with_generator.total} with a generator",
            f"Among the {both_years.total} present in both years, only {both_years.count} do",
            f"Of the {stopped.total} gone from the records, {stopped.count} ({stopped.share_pct:.1f}%) handled no waste in their last record",
            f"{of('possible_missed_links_of_earlier_start_years')[1]} report a start year before 2005",
            f"It finds {count('possible_missed_links_of_earlier_start_years')} pairs with a gap of one to four years",
            f"into {count('rejoined_both_points', 2)} from facilities present in both years, {count('rejoined_appearing_points', 2)} from "
            f"new ones, and {count('rejoined_disappearing_points', 2)} from those gone",
            f"{of('continuing_gained_generator')[0]} gained a generator and {of('continuing_lost_generator')[0]} no longer report one",
            f"Of the {of('appearing_generators_municipality_code_disappeared')[1]} facilities new to the records with a generator, "
            f"{of('appearing_generators_municipality_code_disappeared')[0]} are under the same local authority as one that is gone",
            f"This gives {of('same_municipality_scenario_pairs')[0]} pairs",
            f"would supply {count('same_municipality_scenario_both_points', 1)} of the 19.5 points",
            "neither an estimate nor",
            f"{of('lineages_first_without_generator_later_with')[0]} of the {of('lineages_first_without_generator_later_with')[1]:,} "
            "histories that start without a generator later report one",
            f"In FY2024, {of('generators_1950_to_1999_kw')[0]} of the {of('generators_1950_to_1999_kw')[1]} facilities with a generator "
            "report between 1,950 and 1,999 kW",
        ],
    )

    # Section 4.1: why a minority of facilities handles most of the waste.
    fleet = pd.read_csv(REPO_ROOT / "data" / "processed" / "incineration_panel_identified.csv", low_memory=False)
    waste, output, rating, capacity = (
        pd.to_numeric(fleet[name], errors="coerce").fillna(0)
        for name in ("throughput_t_year", "power_generated_mwh", "power_capacity_kw", "capacity_t_day")
    )
    latest = fleet["fiscal_year"].eq(2024) & waste.gt(0)
    means = [waste[latest & chosen].mean() for chosen in (output.gt(0), output.eq(0))]
    started = int((waste.gt(0) & output.gt(0) & rating.gt(0)).sum())
    yearly = pd.DataFrame({"year": fleet["fiscal_year"], "has": rating.gt(0), "waste": waste, "covered": waste.where(output.gt(0), 0)})
    yearly = yearly.groupby("year").agg(has=("has", "mean"), waste=("waste", "sum"), covered=("covered", "sum"))
    yearly["volume"] = yearly["covered"] / yearly["waste"]
    distance = 100 * (yearly["volume"] - yearly["has"])
    # The mix of three sizes in FY2005, applied to the shares of FY2024.
    band = pd.cut(capacity.where(capacity.gt(0)), [0, 100, 300, math.inf], right=False, labels=["small", "middle", "large"])
    by_size = pd.DataFrame({"year": fleet["fiscal_year"], "band": band, "has": rating.gt(0)}).dropna()
    by_size = by_size[by_size["year"].isin([2005, 2024])].groupby(["year", "band"], observed=True)["has"].agg(["sum", "count"])
    early, final = by_size.loc[2005], by_size.loc[2024]
    fixed_mix = 100 * ((final["sum"] / final["count"] - early["sum"] / early["count"]) * early["count"]).sum() / early["count"].sum()
    listed = lambda table: "{} of {} {{}}, {} of {} {{}}, and {} of {} {{}}".format(  # noqa: E731
        *(int(table.loc[name, column]) for name in ("small", "middle", "large") for column in ("sum", "count"))
    )
    add(
        "assignment_size_and_sample_start",
        "Report the mean waste per facility, the distance between the two shares, the size mix, and the start of the RQ2 sample",
        [
            f"handled about {round(means[0], -4):,.0f} tonnes on average",
            f"without generating handled about {round(means[1], -3):,.0f}",
            f"stayed between {math.floor(distance.min())} and {math.ceil(distance.max())} percentage points in every year",
            f"rose from {100 * yearly.loc[2005, 'has']:.1f}% to {100 * yearly.loc[2024, 'has']:.1f}%",
            f"rose from {100 * yearly.loc[2005, 'volume']:.1f}% to {100 * yearly.loc[2024, 'volume']:.1f}%",
            f"from {early.loc['middle', 'count']} to {final.loc['middle', 'count']}, while the number with a generator doubled from "
            f"{early.loc['middle', 'sum']} to {final.loc['middle', 'sum']}",
            f"the share would still have risen by {fixed_mix:.1f} points",
            listed(early).format("below 100 t/day", "at 100-299 t/day", "at 300 t/day or more"),
            listed(final).replace(" {}", ""),
            f"Of the {started:,} records with a generator, waste handled, and electricity generated, {started - len(sample)} fail at "
            f"least one test, which leaves {len(sample):,}",
            f"There are {bounded.loc['records', 'fy2005']:.0f} in FY2005 and {bounded.loc['records', 'fy2024']:.0f} in FY2024. The "
            f"comparison of start periods keeps {bounded.loc['records', 'fy2005'] - late - over:.0f} and",
        ],
    )

    # Appendix Table B.3: generation by facility size and start year.
    cells = pd.read_csv(OUTPUT_DIR / "generation_by_size_and_start_year.csv")
    last, first_year = (cells[cells["fiscal_year"].eq(year)] for year in (2024, 2005))
    is_large = lambda table: table[table["size_group"].eq("100 t/day or more")].set_index("start_year_group")  # noqa: E731
    large, large_first = is_large(last), is_large(first_year)
    old = large.loc[["Before 1990", "1990-1999"]]
    change = lambda group: (  # noqa: E731
        f"{large_first.loc[group, 'generating_pct']:.1f}% to {large.loc[group, 'generating_pct']:.1f}% for"
    )
    add(
        "assignment_generation_by_size_and_start",
        "Appendix Table B.3 and Section 4.2 report generation by facility size and start period",
        [
            f"{large.loc['Before 1990', 'generating_pct']:.1f}% of those started before 1990 generate, against "
            f"{large.loc['2010 or later', 'generating_pct']:.1f}% of those started in 2010 or later",
            f"{change('Before 1990')} facilities started before 1990",
            f"{change('1990-1999')} those started in 1990-1999",
            f"{large_first.loc['Before 1990', 'generating_pct']:.1f}% of the large facilities started before 1990 generated, "
            f"{large_first.loc['1990-1999', 'generating_pct']:.1f}% of those from 1990-1999, and "
            f"{large_first.loc['2000-2009', 'generating_pct']:.1f}% of those from 2000-2009",
            f"The {old['not_generating'].sum()} large facilities started before 2000 that do not generate "
            f"({old.loc['Before 1990', 'not_generating']} from before 1990 and {old.loc['1990-1999', 'not_generating']} from 1990-1999) "
            f"handled {old['waste_without_generation_t'].sum() / 1e6:.2f} million tonnes",
            f"{old['share_of_waste_without_generation_pct'].sum():.1f}% of the waste handled without generating and "
            f"{old['share_of_all_waste_pct'].sum():.1f}% of all waste",
            f"({old['share_of_waste_without_generation_pct'].sum():.1f}%) was handled at just {old['not_generating'].sum()} large facilities",
            f"Of the {old['not_generating'].sum()}, {count('old_100t_not_generating_under_200t')} are built for less than 200 t/day",
            f"{of('started_2010_70_to_99t_generating')[0]} of {of('started_2010_70_to_99t_generating')[1]} built for 70-99 t/day "
            f"generate, against {of('started_2010_under_70t_generating')[0]} of {of('started_2010_under_70t_generating')[1]} below 70 t/day",
            f"Of {of('first_operating_record_with_generator')[1]} large facilities, new or rebuilt, whose first year is in the records, "
            f"{of('first_operating_record_with_generator')[0]} had a generator in that year",
            "Every facility of 300 t/day or more started since 1990 generates",
        ],
        [
            [
                row.start_year_group,
                f"{row.records}",
                f"{row.generating}",
                f"{row.generating_pct:.1f}%",
                f"{row.waste_without_generation_t / 1e6:.2f}",
                f"{row.share_of_all_waste_pct:.1f}%",
            ]
            for row in last.itertuples()
        ],
        len(set(of("started_1990_300t_generating"))) == 1
        # "The older groups had changed little since FY2005."
        and (large["generating_pct"] - large_first["generating_pct"]).loc[["Before 1990", "1990-1999"]].abs().max() < 7.0,
    )
    guards += turnover_report_guards(prose, table_row)
    guards += table_guards(prose, table_row)
    guards += repeat_guards(prose)
    return guards


def turnover_report_guards(prose: str, table_row: Any) -> list[tuple[str, bool, str]]:
    """Check the thesis numbers that come from the facility-change field, the second linkage, and the further checks."""
    facts = pd.read_csv(OUTPUT_DIR / "facility_change_counts.csv").set_index("measure")
    n = lambda name: f"{facts.loc[name, 'value']:,.0f}"  # noqa: E731
    of = lambda name: f"{facts.loc[name, 'of']:,.0f}"  # noqa: E731
    v = lambda name, places=1: f"{facts.loc[name, 'value']:.{places}f}"  # noqa: E731
    pct = lambda name: f"{100 * facts.loc[name, 'value'] / facts.loc[name, 'of']:.1f}%"  # noqa: E731
    second = pd.read_csv(OUTPUT_DIR / "second_linkage_split.csv").set_index("version")
    main, strict, loose = (second.loc[next(name for name in second.index if name.startswith(start))] for start in ("Main", "Stricter", "Looser"))
    gains = pd.read_csv(OUTPUT_DIR / "second_linkage_gains.csv").set_index("measure")
    more = pd.read_csv(OUTPUT_DIR / "review_further_checks.csv").set_index("measure")
    m = lambda name, places: f"{more.loc[name, 'value']:.{places}f}"  # noqa: E731
    error = lambda name: f"{more.loc[name, 'of_or_standard_error']:.2f}"  # noqa: E731
    cohorts = ("Before 1990", "1990-1999", "2000-2009")
    listed = lambda stem, places=2: "{}, {}, and {}".format(*(m(f"{stem}_{cohort}", places) for cohort in cohorts))  # noqa: E731
    lead = pd.read_csv(OUTPUT_DIR / "review_size_against_factor.csv").set_index(["sample", "cohort"])
    close = lead.loc[("Without start-year records", "2000-2009")]
    early_half = lead.loc[("FY2005-FY2014 only", "2000-2009")]
    both_limits = lead.loc[("FY2005-FY2014 only, without start-year records", "2000-2009")]
    robust = pd.read_csv(OUTPUT_DIR / "review_cohort_gap_robustness.csv").set_index(["check", "cohort"])
    small = [100 * -math.expm1(robust.loc[("Without generators of 500 kW or less", cohort), "generator_size_part"]) for cohort in cohorts]
    reached = lambda name: (  # noqa: E731
        int(more.loc[f"reaches_grant_size_{name}", "value"]), int(more.loc[f"reaches_grant_size_{name}", "of_or_standard_error"])
    )
    reach = lambda name: f"{100 * reached(name)[0] / reached(name)[1]:.0f}%"  # noqa: E731
    within = json.loads((OUTPUT_DIR / "manifests" / "05_panel_regression.json").read_text(encoding="utf-8"))["metadata"]
    turnover = float(facts.loc["points_from_reported_lineages", "of"])
    words = {0: "None", 2: "two", 5: "five", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
    word = lambda name: words[int(facts.loc[name, "value"])]  # noqa: E731
    first_places, running = "replacement_100t_generator_before", "large_same_start_generating"
    groups = {
        "assignment_owner_reports": [
            f"becomes {v('joined_national_turnover_share_pct', 0)}% to {v('joined_national_turnover_share_first_year_reference_pct', 0)}% when "
            f"the {of('missed_links_same_year')} pairs of Section 4.2 are joined",
            f"{v('joined_national_turnover_share_pct')}%, {v('joined_national_turnover_share_first_year_reference_pct')}%, or "
            f"{v('joined_national_turnover_share_average_reference_pct')}% when the {of('missed_links_same_year')} likely missed links",
            f"With all {of('missed_links_same_year')} joined, {pct('outside_pairs_appearing_reported_new')} of the new facilities were reported "
            f"as new, and {pct('outside_pairs_disappearing_reported_closed_from_fy2009')} of those last seen from FY2009 as closed",
            f"Owners reported {pct('appearing_reported_new')} of the facilities new to the records as new, and "
            f"{pct('disappearing_reported_closed')} of those gone from them as closed",
            f"Owners reported {n('appearing_reported_new')} of the {of('appearing_reported_new')} facilities new to the records "
            f"({pct('appearing_reported_new')}) as new after FY2005, and {n('disappearing_reported_closed')} of the "
            f"{of('disappearing_reported_closed')} gone from them ({pct('disappearing_reported_closed')}) as closed",
            f"Among facilities last seen since then, the share is {pct('disappearing_reported_closed_when_markable')}",
            f"only about {v('random_cut_later_part_reported_new_pct', 0)}% of the later parts were reported as new",
            f"supply {v('points_from_reported_lineages')} of the {turnover:.1f} points that do not come from facilities present in both years",
            f"Of the {of('appearing_generators_reported_new')} facilities new to the records with a generator, owners reported "
            f"{n('appearing_generators_reported_new')} as new",
            f"{n('early_start_appearing_explained_by_pairs')} of these closely match one that is gone",
            f"{word('missed_links_same_year')} more in which the old and the new row share a year",
            f"Joining all {of('missed_links_same_year')} gives {v('joined_both_points', 2)}, {v('joined_appearing_points', 2)}, and "
            f"{v('joined_disappearing_points', 2)}",
        ],
        "assignment_generator_gains": [
            f"a facility of 100-120 t/day started in 2010 or later typically has about "
            f"{round(facts.loc['started_2010_100_to_120t_median_generator_kw', 'value'], -2):,.0f} kW",
            f"{of('changed_episode_start_year_five_or_more_later')} changed episode, and "
            f"{n('changed_episode_start_year_five_or_more_later')} of these count as rebuilt",
            f"{n('gained_rebuilt')} of the {of('gained_rebuilt')} had been rebuilt, and {n('gained_small_unit')} others added a generator "
            "of 350 kW or less",
            f"the share rises by {v('above_350kw_total_points')} points in all records but by only {v('above_350kw_both_points')} points",
            f"Of these, {n('first_generator_new_plant')} were new facilities recorded before their generator was, and "
            f"{n('first_generator_rebuilt')} were rebuilt. Of the other "
            f"{facts.loc['first_generator_small_unit', 'value'] + facts.loc['first_generator_larger_unit', 'value']:.0f}, "
            f"{n('first_generator_small_unit')} added a generator of 350 kW or less",
            f"the rise is {v('active_total_points')} points, and those that did so in both years supply {v('active_both_points')} of them",
            f"Table 4 follows the {of('large_no_generation_fy2005_left')} large facilities that handled waste without generating in FY2005",
            f"None of the {n('large_no_generation_fy2005_left')} facilities gone from the records ever reported a generator",
            f"Of the {of(running)} with no reported rebuild, only {n(running)} generated in FY2024, and "
            f"{word(f'{running}_small_unit')} of the {n(running)} have a generator of 350 kW or less",
            f"Of the {of('large_later_start_generating')} that were rebuilt, {word('large_later_start_generating')} generate",
            f"Of {of(running)} facilities of that size that did not generate in FY2005 and kept running with no reported rebuild, only "
            f"{n(running)} generated in FY2024",
            f"Of {of(running)} large facilities that did not generate in FY2005 and kept running with no reported rebuild, only "
            f"{n(running)} generated in FY2024",
        ],
        "assignment_replacement_places": [
            f"In {of(first_places)} places, a facility reported as closed was followed by a large one reported as new",
            f"In all {n('replacement_100t_generator_after')}, a new facility had a generator. In only {n(first_places)} did a closed facility have one",
            f"In {n('replacement_100t_closed_one_of_100t')} of the {of('replacement_100t_closed_one_of_100t')} places, a closed facility was "
            "also of 100 t/day or more",
            f"In {word('replacement_100t_none_before_but_another_running_generator')} of the "
            f"{of('replacement_100t_none_before_but_another_running_generator')} places where no closed facility had a generator, another "
            "facility in the municipality already generated",
            f"there are {of('replacement_closed_100t_none_before_generator_after')} places where no closed facility had a generator, and a "
            f"new one had a generator in {n('replacement_closed_100t_none_before_generator_after')} of them",
            f"there are {of('replacement_70t_generator_after')} places. A closed one had a generator in "
            f"{n('replacement_70t_generator_before')} of them and a new one in {n('replacement_70t_generator_after')}",
            f"a new facility had a generator in {n('replacement_70t_generator_after')} of {of('replacement_70t_generator_after')} places",
            f"Below 70 t/day there are {of('replacement_under_70t_generator_after')} places. A closed one had a generator in one of them, and "
            f"a new one in {word('replacement_under_70t_generator_after')}",
            f"although a closed facility was also large in {n('replacement_100t_closed_one_of_100t')} of the {of(first_places)}",
            f"in {n('running_100t_generator_next_year_no_rebuild')} of {of('running_100t_generator_next_year_no_rebuild')} cases "
            f"({pct('running_100t_generator_next_year_no_rebuild')})",
        ],
        "assignment_ministry_reconciliation": [
            f"because {n('fy2024_reported_closed_with_waste')} of the {n('fy2024_reported_closed')} still handled waste in FY2024",
            f"the rise since FY2005 would be {v('without_closed_total_points')} points instead of 19.5, with "
            f"{v('without_closed_both_points')} points instead of 2.2",
            f"{n('fy2024_reported_closed')} are reported as closed during the year and one was set up by a prefecture, which leaves "
            f"{n('ministry_rule_records')}. Of these, {n('ministry_rule_with_capacity')} report a generator, and two more share one, which gives "
            f"{facts.loc['ministry_rule_with_capacity', 'value'] + facts.loc['ministry_rule_shared_generator', 'value']:.0f}",
            f"The {n('ministry_rule_heat_use')} facilities that report some use of waste heat also match",
            f"{n('no_waste_fy2024_suspended')} were suspended, {n('no_waste_fy2024_under_construction')} were under construction, "
            f"{n('no_waste_fy2024_closed')} were reported as closed, and {word('no_waste_fy2024_no_reason')} give no reason",
            f"Among facilities that handled waste, the FY2024 share is {v('active_capacity_coverage_fy2024_pct')}%",
            f"{n('no_generation_some_heat_use')} report some use of heat and handled {v('no_generation_some_heat_use_share_of_waste_pct')}% of "
            f"all waste. Of the {n('no_generation_some_heat_use')}, {n('no_generation_onsite_hot_water')} report hot water used on site. "
            f"The other {n('no_generation_no_heat_use')} report none and handled "
            f"{v('no_generation_no_heat_use_share_of_waste_pct')}%",
            f"The {n('no_generation_no_heat_use')} that report neither electricity nor heat use handled "
            f"{v('no_generation_no_heat_use_share_of_waste_pct')}% of all waste",
            f"{'Four' if n('old_large_no_generation_closed_in_fy2024') == '4' else '?'} of them were reported as closed in FY2024",
        ],
        "assignment_waste_and_generation_shift": [
            f"the waste handled at other facilities fell by {-facts.loc['waste_at_other_facilities_change_pct', 'value']:.0f}%, from "
            f"{v('waste_at_other_facilities_fy2005_million_t')} to {v('waste_at_other_facilities_fy2024_million_t')} million tonnes",
            f"they handled only {v('waste_at_generating_facilities_change_pct', 0)}% more than in FY2005",
            f"rose only at the {of('changed_episode_generation_ratio')} whose asset episode changed",
            f"The reported start year of {of('same_episode_generation_change_pct')} of them never shifted by three years or more from one record to the next",
            f"At the other {of('same_episode_generation_change_pct')}, inside the limits, {of('mwh_per_t_same_episode_within_bounds_fy2005')} "
            f"generated in FY2005 and {of('mwh_per_t_same_episode_within_bounds_fy2024')} in FY2024",
            f"Their electricity per tonne therefore rose by {v('mwh_per_t_change_same_episode_within_bounds_pct', 0)}%",
            f"generation at the {of('same_episode_generation_change_pct')} fell by "
            f"{-facts.loc['generation_change_same_episode_all_records_pct', 'value']:.0f}%, and electricity per tonne rose by "
            f"{v('mwh_per_t_change_same_episode_all_records_pct', 0)}%, from "
            f"{1000 * facts.loc['mwh_per_t_same_episode_all_records_fy2005', 'value']:.0f} to "
            f"{1000 * facts.loc['mwh_per_t_same_episode_all_records_fy2024', 'value']:.0f} kWh",
            f"For all {of('generation_change_both_years_all_records_pct')}, generation rose by "
            f"{v('generation_change_both_years_all_records_pct', 0)}% on all records and by "
            f"{v('generation_change_both_years_within_bounds_pct', 0)}% inside the limits",
            f"the waste they handled fell by {-facts.loc['waste_with_generation_change_same_episode_within_bounds_pct', 'value']:.0f}%",
            f"They generated {-facts.loc['same_episode_generation_change_pct', 'value']:.0f}% less electricity",
        ],
        "assignment_second_linkage": [
            f"A second linking method gives facilities present in both years {main['both_points']:.1f} points instead of 2.2",
            f"it gives {main['histories']:,.0f} histories, and {main['thesis_adjacent_links_also_found_pct']:.1f}% of its links between "
            "neighboring years agree with the main ones",
            f"the method splits {gains.loc['gained_generator_split_in_two', 'value']:.0f}, and "
            f"{gains.loc['gained_generator_split_and_rebuilt', 'value']:.0f} of these were rebuilt",
            f"split into {main['both_points']:.1f} from facilities present in both years, {main['appearing_points']:.1f} from new ones, and "
            f"{main['disappearing_points']:.1f} from those gone",
            f"A stricter version gives {strict['both_points']:.1f} and a looser one {loose['both_points']:.1f}",
        ],
        "assignment_component_checks": [
            f"({close['size_minus_factor']:.2f}, 95% CI {close['ci_low']:.2f} to {close['ci_high']:+.2f})",
            f"it is {-close['size_minus_factor']:.2f} (95% CI {-close['ci_high']:.2f} to {-close['ci_low']:.2f}) without first-year "
            f"records and {-early_half['size_minus_factor']:.2f} ({-early_half['ci_high']:.2f} to {-early_half['ci_low']:.2f}) in "
            "FY2005-FY2014",
            f"ran fuller than the newest, and this part ({robust.loc[('FY2005-FY2014 only', '2000-2009'), 'utilization_part']:.2f}) is almost "
            f"as large as the part from generator size ({robust.loc[('FY2005-FY2014 only', '2000-2009'), 'generator_size_part']:.2f})",
            f"generator use is larger by {both_limits['size_minus_factor']:.2f} ({both_limits['ci_low']:.2f} to {both_limits['ci_high']:.2f})",
            f"is {within['within_total_log_design_intensity']:.3f} for generator size, {within['within_total_log_gross_intensity']:.3f} for "
            f"electricity per tonne, and {within['within_total_log_capacity_factor']:.3f} for generator use",
            f"Without the {m('small_generator_records', 0)} records with a generator of 500 kW or less, generators at older facilities are "
            f"smaller by {small[0]:.0f}%, {small[1]:.0f}%, and {small[2]:.0f}%",
            f"against {m('offsite_heat_share_2010 or later_pct', 0)}% in the newest group. Adding this to the models gives gaps of "
            f"{listed('gap_with_offsite_heat')}",
            f"Among the {more.loc['records_without_offsite_heat', 'value']:,.0f} records that report no such supply, the gaps are smaller, at "
            f"{listed('gap_without_offsite_records')}, with generator-size parts of {listed('size_gap_without_offsite_records')}",
            f"{reach('2010 or later')} of the generating facilities started in 2010 or later reach it, against {reach('2000-2009')} for "
            f"2000-2009 and {reach('1990-1999')} for 1990-1999",
            "{} of the {} generating facilities started in 2010 or later, {} of {} from 2000-2009, {} of {} from 1990-1999, and {} of {} from "
            "before 1990".format(*(value for name in ("2010 or later", *cohorts[::-1]) for value in reached(name))),
            f"12% corresponds to about {m('grant_12_percent_kw_per_t_day', 0)} kW per t/day and 25% to about "
            f"{m('grant_25_percent_kw_per_t_day', 0)} kW",
            f"This check uses {more.loc['adjacent_year_pairs', 'value']:,.0f} pairs of neighboring years",
            f"its generator use is {m('utilization_elasticity_of_capacity_factor', 1)}% lower (SE "
            f"{error('utilization_elasticity_of_capacity_factor')}). Its electricity per tonne is only "
            f"{m('utilization_elasticity_of_mwh_per_t', 2)}% lower (SE {error('utilization_elasticity_of_mwh_per_t')})",
            f"rises by about {m('mean_mwh_per_t_change_waste_fell_pct', 1)}% a year whether the waste fell or not",
        ],
    }
    conditions = {
        "assignment_replacement_places": facts.loc["replacement_100t_lost_generator", "value"] == 0
        and facts.loc["replacement_under_70t_generator_before", "value"] == 1
        and facts.loc["replacement_under_70t_generator_after", "value"] == 2,
        "assignment_generator_gains": facts.loc["large_no_generation_fy2005_left_ever_reported_generator", "value"] == 0
        and facts.loc["changed_episode_start_year_three_or_four_later", "value"] == 0
        and all(
            table_row(row)
            for row in (
                ["Kept running, no reported rebuild", of(running), n(running)],
                ["Kept running, rebuilt by the reported start year", of("large_later_start_generating"), n("large_later_start_generating")],
                ["Still in the records, handled no waste in FY2024", n("large_no_generation_fy2005_idle"), "0"],
                ["Gone from the records", n("large_no_generation_fy2005_left"), "-"],
                [
                    "All",
                    of("large_no_generation_fy2005_left"),
                    f"{facts.loc[running, 'value'] + facts.loc['large_later_start_generating', 'value']:.0f}",
                ],
            )
        ),
        "assignment_second_linkage": gains.loc["gained_generator_split_and_rebuilt", "value"] > 0.9 * gains.loc["gained_generator_split_in_two", "value"],
        "assignment_component_checks": all(
            64 < more.loc[f"offsite_heat_share_{cohort}_pct", "value"] < 69 for cohort in ("Before 1990", "1990-1999")
        )
        and "About two-thirds of the records in the two oldest groups report heat supplied to users off site" in prose
        and round(more.loc["mean_mwh_per_t_change_waste_did_not_fall_pct", "value"], 1)
        == round(more.loc["mean_mwh_per_t_change_waste_fell_pct", "value"], 1),
    }
    checks = []
    for name, phrases in groups.items():
        absent = [phrase for phrase in phrases if phrase not in prose]
        checks.append((name, not absent and bool(conditions.get(name, True)), "; ".join(phrases) + ("" if not absent else f". MISSING: {absent}")))
    return checks


def table_guards(prose: str, table_row: Any) -> list[tuple[str, bool, str]]:
    """Check every row of the result tables that no other rule reads cell by cell."""
    rows: list[list[str]] = []
    phrases: list[str] = []
    cohorts = ("Before 1990", "1990-1999", "2000-2009")

    # Table 3 and Appendix Table B.2: groups of facilities in both years.
    groups = pd.read_csv(OUTPUT_DIR / "review_endpoint_group_sizes.csv").set_index(["group", "fiscal_year"])
    examiner = pd.read_csv(OUTPUT_DIR / "examiner_sensitivities.csv").set_index("check")["value"]
    part = lambda name: f"{float(examiner[f'Composition: {name} (points)']):.1f}"  # noqa: E731
    share = lambda group, year: 100 * groups.loc[(group, year), "with_generator"] / groups.loc[(group, year), "lineages"]  # noqa: E731
    count = lambda group, year: f"{groups.loc[(group, year), 'lineages']:,}"  # noqa: E731
    size = lambda group, year: f"{groups.loc[(group, year), 'median_t_day']:g}"  # noqa: E731
    main_cell = lambda group, year: f"{groups.loc[(group, year), 'with_generator']} ({share(group, year):.1f}%)"  # noqa: E731
    strict_cell = lambda group, year: f"{share(group, year):.1f}% ({groups.loc[(group, year), 'with_generator']})"  # noqa: E731
    every, both, gone, new = "All records", "Lineages in both years", "Lineages in FY2005 only", "Lineages in FY2024 only"
    rows += [
        ["Present in both years", count(both, 2005), main_cell(both, 2005), count(both, 2024), main_cell(both, 2024), part("continuing lineages")],
        ["Gone from the records by FY2024", count(gone, 2005), main_cell(gone, 2005), "-", "-", part("disappearing records")],
        ["New to the records since FY2005", "-", "-", count(new, 2024), main_cell(new, 2024), part("appearing records")],
        ["All facilities", count(every, 2005), main_cell(every, 2005), count(every, 2024), main_cell(every, 2024), part("total change")],
        ["Gone from the records by FY2024", count(gone, 2005), strict_cell(gone, 2005), "-", "-", size(gone, 2005)],
        ["New to the records since FY2005", count(new, 2024), "-", strict_cell(new, 2024), "-", size(new, 2024)],
    ]
    for label, group in (
        ("All records", every),
        ("Present in both years", both),
        ("In both years, same asset episode", "In both years, same asset episode"),
        ("Present in all 20 years", "Lineages in all 20 fiscal years"),
    ):
        number = count(group, 2005) if count(group, 2005) == count(group, 2024) else f"{count(group, 2005)} / {count(group, 2024)}"
        rows.append([label, number, strict_cell(group, 2005), strict_cell(group, 2024), f"{share(group, 2024) - share(group, 2005):+.1f}",
                     f"{size(group, 2005)} / {size(group, 2024)}"])
    at_least = lambda year, limit: f"{groups.loc[(every, year), f'share_{limit}_t_day_or_more_pct']:.1f}%"  # noqa: E731
    phrases.append(
        f"at 100 t/day or more rose from {at_least(2005, 100)} to {at_least(2024, 100)}, and at 300 t/day or more from "
        f"{at_least(2005, 300)} to {at_least(2024, 300)}"
    )

    # Appendix Table A.1: coefficients.
    names = {
        "log_installed_capacity_kw": "Log installed capacity (kW)", "log_electrical_capacity_factor": "Log generator use",
        "cohort_Before 1990": "Started before 1990", "cohort_1990-1999": "Started 1990-1999", "cohort_2000-2009": "Started 2000-2009",
        "log_capacity_t_day": "Log facility size", "capacity_utilization_raw": "How full the facility runs",
    }
    models = pd.read_csv(OUTPUT_DIR / "raw_quantity_component_results.csv")
    models = models[models["outcome"].isin(names)]
    rows += [
        [names[row.outcome], names[row.term], f"{row.coefficient:.3f}", f"{row.standard_error:.3f}", f"{row.ci_low:.3f} to {row.ci_high:.3f}",
         f"{row.r_squared:.3f}"]
        for row in models.itertuples()
    ]

    # Appendix Table A.4: the three parts in logarithms.
    intervals = pd.read_csv(OUTPUT_DIR / "component_intervals.csv").set_index(["component", "cohort"])
    for cohort in cohorts:
        row = [cohort]
        for component in ("log_design_component", "log_capacity_factor_component", "negative_log_utilization_component",
                          "direct_log_gross_intensity_difference"):
            low, high = (float(intervals.loc[(component, cohort), name]) for name in ("ci_low", "ci_high"))
            value = float(intervals.loc[(component, cohort), "estimate"])
            row.append(f"{value:+.3f} ({low:+.3f} to {high:+.3f})")
        lower = [-100 * math.expm1(number) for number in (value, high, low)]
        rows.append([*row, f"{lower[0]:.1f}% lower ({lower[1]:.1f}% to {lower[2]:.1f}%)"])

    # Appendix Table A.6: the energy in the waste.
    sample = build_regression_frame()
    heated = sample[sample["heating_value_mj_kg"].between(3.0, 25.0)]
    energy = heated["heating_value_mj_kg"] / 3.6
    heated = heated.assign(ratio=heated["energy_efficiency_raw_mwh_per_t"] / energy, group=heated["reported_start_year_cohort"].astype(str))
    thermal = pd.read_csv(OUTPUT_DIR / "review_thermal_check.csv")
    thermal = thermal[thermal["sample"].eq("Records with a plausible heating value")].set_index("cohort")
    for cohort in (*cohorts, "2010 or later"):
        chosen = heated[heated["group"].eq(cohort)]
        gaps = ["0", "0", "0"] if cohort not in thermal.index else [
            f"{thermal.loc[cohort, 'gross_mwh_t_gap']:.3f}", f"{thermal.loc[cohort, 'conversion_ratio_part']:.3f}",
            f"{thermal.loc[cohort, 'heating_value_part']:+.3f}",
        ]
        rows.append([cohort, f"{len(chosen):,}", f"{chosen['heating_value_mj_kg'].median():.2f}", f"{100 * chosen['ratio'].median():.1f}%", *gaps])

    # Appendix Table A.8: records by start period and year.
    by_year = pd.crosstab(sample["reported_start_year_cohort"].astype(str), sample["fiscal_year"])
    years = [2005, 2010, 2015, 2020, 2024]
    rows += [[cohort, *(f"{by_year.loc[cohort, year]}" for year in years), f"{by_year.loc[cohort].sum():,}"] for cohort in (*cohorts, "2010 or later")]
    rows.append(["All records", *(f"{by_year[year].sum()}" for year in years), f"{len(sample):,}"])

    # Appendix Table B.1: the records of FY2024.
    fleet = pd.read_csv(REPO_ROOT / "data" / "processed" / "incineration_panel_identified.csv", low_memory=False)
    fleet = fleet[fleet["fiscal_year"].eq(2024)]
    waste, output, rating = (
        pd.to_numeric(fleet[name], errors="coerce").fillna(0) for name in ("throughput_t_year", "power_generated_mwh", "power_capacity_kw")
    )
    for label, chosen in (
        ("Handled waste and generated electricity", waste.gt(0) & output.gt(0)),
        ("Handled waste, no electricity generated", waste.gt(0) & output.le(0)),
        ("Has a generator, handled no waste", waste.le(0) & rating.gt(0)),
        ("No generator, handled no waste", waste.le(0) & rating.le(0)),
        ("All records", waste.ge(0)),
    ):
        tonnes = waste[chosen].sum()
        rows.append([label, f"{chosen.sum():,}", f"{100 * chosen.mean():.1f}%", f"{tonnes / 1e6:.2f}" if tonnes else "0",
                     f"{100 * tonnes / waste.sum():.1f}%"])
    # "Every facility that had a generator and handled waste also generated."
    consistent = not (rating.gt(0) & waste.gt(0) & output.le(0)).any()

    # Appendix B.5: how much the turnover share depends on the method, and the energy in the waste.
    facts = pd.read_csv(OUTPUT_DIR / "facility_change_counts.csv").set_index("measure")["value"]
    known, arrive, leave = (
        groups.loc[(name, year), "with_generator"] / groups.loc[(name, year), "lineages"] for name, year in ((every, 2005), (new, 2024), (gone, 2005))
    )
    last = groups.loc[(every, 2024), "with_generator"] / groups.loc[(every, 2024), "lineages"]
    weight_new = groups.loc[(new, 2024), "lineages"] / groups.loc[(every, 2024), "lineages"]
    weight_gone = groups.loc[(gone, 2005), "lineages"] / groups.loc[(every, 2005), "lineages"]
    turnover = [
        100 - 100 * float(examiner["Composition: continuing lineages (points)"]) / float(examiner["Composition: total change (points)"]),
        *(100 * (weight_new * (arrive - level) - weight_gone * (leave - level)) / (last - known) for level in (known, (known + last) / 2)),
    ]
    phrases += [
        "the part is {:.1f}%, {:.1f}%, or {:.1f}% of the rise in the share of facilities".format(*turnover),
        f"the calculated value rose by {facts['heating_value_calculated_change_pct']:.0f}% from FY2005 to FY2024 and the measured value by "
        f"{facts['heating_value_measured_change_pct']:.0f}%",
        f"account for {facts['heating_value_calculated_share_of_national_rise_pct']:.0f}% and "
        f"{facts['heating_value_measured_share_of_national_rise_pct']:.0f}% of the rise in logarithms",
        f"could account for {facts['heating_value_calculated_share_of_national_rise_pct']:.0f}% to "
        f"{facts['heating_value_measured_share_of_national_rise_pct']:.0f}% of the rise",
    ]

    absent = [" | ".join(row) for row in rows if not table_row(row)] + [phrase for phrase in phrases if phrase not in prose]
    detail = f"{len(rows)} table rows and {len(phrases)} sentences agree with the data" + (f". MISSING: {absent}" if absent else "")
    return [("assignment_full_tables", consistent and not absent, detail + ".")]


def repeat_guards(prose: str) -> list[tuple[str, bool, str]]:
    """Check that the headline numbers stay the same wherever the thesis repeats them, and a few single counts."""
    facts = pd.read_csv(OUTPUT_DIR / "facility_change_counts.csv").set_index("measure")
    groups = pd.read_csv(OUTPUT_DIR / "review_endpoint_group_sizes.csv").set_index(["group", "fiscal_year"])
    examiner = pd.read_csv(OUTPUT_DIR / "examiner_sensitivities.csv").set_index("check")["value"]
    split = pd.read_csv(OUTPUT_DIR / "national_link_split.csv")
    split = split[split["sample"].eq("Records within bounds")].set_index("quantity")
    robust = pd.read_csv(OUTPUT_DIR / "robustness_component_results.csv")
    main = pd.read_csv(OUTPUT_DIR / "component_intervals.csv").set_index(["component", "cohort"])["estimate"]
    sample = build_regression_frame()

    points = {name: float(examiner[f"Composition: {name} (points)"]) for name in (
        "total change", "continuing lineages", "appearing records", "disappearing records")}
    total, stay, arrive, leave = (f"{value:.1f}" for value in points.values())
    exact = [f"{value:.2f}" for value in points.values()]
    share = lambda group, year: 100 * groups.loc[(group, year), "with_generator"] / groups.loc[(group, year), "lineages"]  # noqa: E731
    first, last = (f"{share('All records', year):.1f}%" for year in (2005, 2024))
    national = [f"{1000 * split.loc['mwh_per_t_all_waste', year]:.0f}" for year in ("fy2005", "fy2024")]
    fall = f"{100 * (1 - split.loc['total_waste_million_t', 'ratio']):.0f}%"
    n = lambda name: f"{facts.loc[name, 'value']:.0f}"  # noqa: E731
    places, before = f"{facts.loc['replacement_100t_generator_before', 'of']:.0f}", n("replacement_100t_generator_before")
    kept, began = f"{facts.loc['large_same_start_generating', 'of']:.0f}", n("large_same_start_generating")
    size_share = lambda cohort: (  # noqa: E731
        f"{100 * main[('log_design_component', cohort)] / main[('direct_log_gross_intensity_difference', cohort)]:.0f}%"
    )
    elasticities = 1 + robust[robust["outcome"].eq("log_generator_design_intensity") & robust["term"].eq("log_capacity_t_day")]["coefficient"]
    small = pd.read_csv(OUTPUT_DIR / "review_further_checks.csv").set_index("measure").loc[
        "installed_capacity_elasticity_without_small_generators", "value"]
    continuous = int(pd.to_numeric(sample["continuous_operation"]).sum())

    # Phrase and how often it must appear: the Abstract, Section 1.1, Section 4 and the Conclusion repeat the main results.
    wanted = {
        f"In {places} places, a facility reported as closed was followed by": 4,
        f"In all {places}, a new facility had a generator. In only {before} did a closed": 4,
        f"only {began} generated in FY2024": 4,
        f"rose by {total} percentage points": 3,
        f"by only {stay} points among facilities present in both years": 2,
        f"({leave} points)": 1,
        f"({arrive} points)": 1,
        f"({leave} of {total} points) needed no new generator": 1,
        f"{stay}, {leave}, and {arrive} of {total} points": 1,
        f"{exact[1]}, {exact[3]}, and {exact[2]} of {exact[0]}": 1,
        f"from {first} in FY2005 to {last} in FY2024, or by {total} percentage points": 1,
        f"would have been {share('Lineages in both years', 2005):.1f}% instead of {first}, which is the {leave} points in the table": 1,
        f"from {national[0]} kWh in FY2005 to {national[1]} kWh in FY2024": 1,
        f"from {national[0]} to {national[1]} kWh, while waste fell by {fall}": 1,
        f"generator size is {size_share('Before 1990')} of the total gap for facilities started before 1990, {size_share('1990-1999')} for "
        f"1990-1999, and {size_share('2000-2009')} for 2000-2009": 1,
        f"lies between {min(elasticities.min(), small):.2f}% and {elasticities.max():.2f}%": 1,
        f"because {continuous:,} of the {len(sample):,} records report full continuous operation": 1,
        f"would be {facts.loc['share_100t_or_more_fy2005_corrected_pct', 'value']:.1f}%": 1,
    }
    counts = {phrase: prose.count(phrase) for phrase in wanted}
    wrong = {phrase: count for phrase, count in counts.items() if count < wanted[phrase]}
    detail = f"{len(wanted)} headline statements appear as often as they should" + (f". TOO FEW: {wrong}" if wrong else "")
    return [("assignment_repeated_numbers", not wrong, detail + ".")]


def build_document_checks(metrics: dict[str, Any]) -> list[dict[str, Any]]:
    checks: list[dict[str, Any]] = []
    texts: dict[str, str] = {}
    for key, path in DOCUMENTS.items():
        required = key != "professor_lineage"
        exists = path.exists()
        checks.append(
            {
                "type": "document_presence",
                "id": f"{key}_present",
                "document": key,
                "path": path,
                "passed": exists or not required,
                "detail": "Required document exists." if required else "Optional lineage checked when present.",
            }
        )
        if exists:
            texts[key] = normalize_document(path.read_text(encoding="utf-8"))

    identity = metrics["identity"]
    fleet = metrics["fleet"]
    adoption = metrics["adoption"]
    components = metrics["components"]
    revision = metrics["revision"]

    if "assignment_thesis_md" in texts:
        text = texts["assignment_thesis_md"]
        add_requirement(
            checks,
            "assignment_fleet_composition_split",
            "assignment_thesis_md",
            re.search(r"Melitz", text) is not None
            and contains_number(text, fleet["all_record_endpoint_change_pct_points"], (2,))
            and contains_number(text, fleet["composition_within_pct_points"], (2,))
            and contains_number(text, fleet["composition_entry_pct_points"], (2,))
            and contains_number(text, fleet["composition_exit_pct_points"], (2,)),
            (
                "Report the exact split of the all-record change: "
                f"{fleet['composition_within_pct_points']:.2f} continuing, "
                f"{fleet['composition_entry_pct_points']:.2f} appearing and "
                f"{fleet['composition_exit_pct_points']:.2f} disappearing points (Melitz and Polanec, 2015)."
            ),
        )
        for check_id, condition, expectation in assignment_thesis_guards(text):
            add_requirement(
                checks, check_id, "assignment_thesis_md", condition, expectation
            )

    manuscript_keys = [
        key
        for key in (
            "manuscript_md",
            "manuscript_tex",
            "professor_manuscript_md",
            "professor_manuscript_tex",
        )
        if key in texts
    ]
    for key in manuscript_keys:
        text = texts[key]
        is_professor_profile = key.startswith("professor_")
        # The thesis states its numbers in everyday words, so its checks look for
        # the whole sentence with line breaks collapsed.
        prose = re.sub(r"\s+", " ", text)
        # The submitted thesis dropped the first-entry question in October
        # 2026; only the journal manuscript still reports the entry model.
        reports_entry = not is_professor_profile
        add_requirement(
            checks,
            "stable_site_identity",
            key,
            (
                # The thesis says "facility history" and gives the technical term in Table 1.
                "administrative link, not a verified physical site" in prose
                and f"The result is {identity['stable_sites']:,} facility histories (stable administrative lineages in the output "
                f"files) and {identity['asset_episodes']:,} asset episodes" in prose
            )
            if is_professor_profile
            else re.search(
                r"(?:reconstruct|identit|resolver|link).{0,80}stable.{0,40}(?:site|lineage)|stable.{0,40}(?:site|lineage).{0,80}(?:reconstruct|identit|resolver|link)",
                text,
                re.IGNORECASE | re.DOTALL,
            )
            is not None
            and contains_context_number(
                text,
                r"stable.{0,30}(?:sites?|lineages?)",
                identity["stable_sites"],
            )
            and contains_context_number(
                text, r"asset episodes?", identity["asset_episodes"]
            ),
            (
                f"Explain administrative-lineage identity and report {identity['stable_sites']:,} lineages "
                f"and {identity['asset_episodes']:,} asset episodes."
            ),
        )
        add_requirement(
            checks,
            "official_code_break",
            key,
            re.search(
                r"FY?2019.{0,120}FY?2020|FY?2020.{0,120}FY?2019",
                text,
                re.IGNORECASE | re.DOTALL,
            )
            is not None
            and re.search(r"official.{0,40}(?:facility )?codes?", text, re.IGNORECASE)
            is not None,
            (
                "Disclose the FY2019-FY2020 official-code regime break and explain why "
                "official codes are not longitudinal identities."
            ),
        )
        add_requirement(
            checks,
            "official_code_gap_bridge",
            key,
            contains_context_number(
                text,
                r"FY?2009.{0,60}FY?2013|FY?2013.{0,60}FY?2009|longer.{0,30}bridge",
                identity["fy2009_fy2013_official_code_overlap"],
            )
            and contains_context_number(
                text,
                r"FY?2009.{0,60}FY?2013|FY?2013.{0,60}FY?2009|longer.{0,30}bridge",
                identity["fy2009_fy2013_stable_site_overlap"],
            ),
            (
                "Report the FY2009-FY2013 bridge exactly: "
                f"{identity['fy2009_fy2013_official_code_overlap']} overlapping official codes and "
                f"{identity['fy2009_fy2013_stable_site_overlap']:,} linked administrative lineages."
            ),
        )
        add_requirement(
            checks,
            "fy2024_count_volume",
            key,
            all(
                phrase in prose
                for phrase in (
                    f"or {fleet['facility_participation_pct']:.1f}%, had a generator",
                    f"facilities that generated electricity handled {fleet['throughput_coverage_pct']:.1f}% of the waste",
                    f"Facilities with a generator hold {fleet['installed_design_capacity_share_pct']:.1f}% of the total facility size in FY2024",
                )
            )
            if is_professor_profile
            else contains_context_number(
                text,
                r"facilit(?:y|ies).{0,40}(?:participation|share|count)|installed[- ]generation",
                fleet["facility_participation_pct"],
                (1,),
            )
            and contains_context_number(
                text,
                r"throughput|waste volume",
                fleet["throughput_coverage_pct"],
                (1,),
            )
            and contains_context_number(
                text,
                r"(?:waste-processing )?(?:design|processing)\s+capacity",
                fleet["installed_design_capacity_share_pct"],
                (1,),
            ),
            (
                "Report the FY2024 count-volume contrast: "
                f"{fleet['facility_participation_pct']:.1f}% facilities, "
                f"{fleet['throughput_coverage_pct']:.1f}% throughput, and "
                f"{fleet['installed_design_capacity_share_pct']:.1f}% design capacity."
            ),
        )
        add_requirement(
            checks,
            "fleet_endpoint_composition",
            key,
            all(
                phrase in prose
                for phrase in (
                    f"{fleet['endpoint_common_change_pct_points']:.2f} points from facilities present in both years",
                    f"They add up to {fleet['all_record_endpoint_change_pct_points']:.2f} points",
                    f"Of these {fleet['endpoint_common_lineages']} facilities",
                    "are therefore never verified openings or closures",
                )
            )
            if is_professor_profile
            else contains_context_number(
                text,
                r"all[- ]record|endpoint|FY?2005.{0,60}FY?2024",
                fleet["all_record_endpoint_change_pct_points"],
                (2,),
            )
            and contains_context_number(
                text,
                r"endpoint[- ]common|observed.{0,40}both",
                fleet["endpoint_common_lineages"],
            )
            and contains_context_number(
                text,
                r"endpoint[- ]common|observed.{0,40}both",
                fleet["endpoint_common_change_pct_points"],
                (2,),
            )
            and re.search(
                r"not (?:verified )?(?:openings?|closures?)|not.{0,40}(?:physical )?(?:opening|closure)|administrative.{0,100}(?:opening|closure)",
                text,
                re.IGNORECASE | re.DOTALL,
            )
            is not None,
            (
                "Distinguish the all-record endpoint increase "
                f"({fleet['all_record_endpoint_change_pct_points']:.2f} points) from "
                f"the {fleet['endpoint_common_lineages']} endpoint-common-lineage "
                f"increase ({fleet['endpoint_common_change_pct_points']:.2f} points), "
                "without interpreting endpoint-only records as physical openings or closures."
            ),
        )
        if is_professor_profile:
            add_requirement(
                checks,
                "fy2024_matched_state_facility_matrix",
                key,
                re.search(
                    rf"Among the {fleet['positive_throughput_facilities']:,} records that handled waste, \d+ have a generator "
                    rf"\({fleet['active_installed_generation_facility_share_pct']:.1f}%\) and \d+ generated electricity "
                    rf"\({fleet['active_positive_output_facility_share_pct']:.1f}%\)",
                    prose,
                )
                is not None
                and re.search(
                    rf"Handled waste and generated electricity\s*[|&]\s*\d+\s*[|&]\s*{fleet['positive_output_facility_share_pct']:.1f}%",
                    prose,
                )
                is not None,
                (
                    "Report the matched FY2024 installed/output by all/active matrix: "
                    f"{fleet['facility_participation_pct']:.1f}/"
                    f"{fleet['active_installed_generation_facility_share_pct']:.1f}% "
                    "installed and "
                    f"{fleet['positive_output_facility_share_pct']:.1f}/"
                    f"{fleet['active_positive_output_facility_share_pct']:.1f}% output."
                ),
            )
        if reports_entry:
            add_requirement(
                checks,
                "firth_method_and_frames",
                key,
                re.search(r"Firth|Jeffreys[- ]prior", text, re.IGNORECASE) is not None
                and all(
                    contains_number(text, value)
                    for value in (
                        adoption["broad_rows"],
                        adoption["broad_sites"],
                        adoption["broad_events"],
                        adoption["prior_rows"],
                        adoption["prior_sites"],
                        adoption["prior_events"],
                        adoption["continuity_rows"],
                        adoption["continuity_sites"],
                        adoption["continuity_events"],
                        adoption["identity_certain_rows"],
                        adoption["identity_certain_sites"],
                        adoption["identity_certain_events"],
                        revision["bootstrap_repetitions"],
                    )
                ),
                (
                    "Name Firth/Jeffreys-prior bias reduction and report broad frame "
                    f"{adoption['broad_rows']:,}/{adoption['broad_sites']:,}/{adoption['broad_events']} "
                    "plus prior-operation frame "
                    f"{adoption['prior_rows']:,}/{adoption['prior_sites']:,}/{adoption['prior_events']} "
                    "and same-episode sensitivity "
                    f"{adoption['continuity_rows']:,}/{adoption['continuity_sites']:,}/"
                    f"{adoption['continuity_events']}; identity-certain sensitivity "
                    f"{adoption['identity_certain_rows']:,}/"
                    f"{adoption['identity_certain_sites']:,}/"
                    f"{adoption['identity_certain_events']}, with "
                    f"{revision['bootstrap_repetitions']} "
                    "lineage bootstraps for the reduced model."
                ),
            )
        if reports_entry:
            add_requirement(
                checks,
                "revised_entry_scale_and_influence",
                key,
                contains_context_number(
                    text,
                    r"300.{0,30}100|100.{0,30}300|odds ratio|scale select",
                    revision["scale_or"],
                    (2,),
                )
                and contains_context_number(
                    text,
                    r"confidence interval|CI|bootstrap",
                    revision["scale_or_ci_low"],
                    (2,),
                )
                and contains_number(text, revision["influence_or_low"], (2,))
                and contains_number(text, revision["influence_or_high"], (2,))
                and contains_context_number(
                    text, r"continuity[- ]lineage", revision["continuity_events"]
                )
                and contains_context_number(
                    text, r"rebuild|replacement", revision["rebuild_events"]
                ),
                (
                    f"Report reduced-model scale OR={revision['scale_or']:.2f} "
                    f"(CI {revision['scale_or_ci_low']:.2f}-"
                    f"{revision['scale_or_ci_high']:.2f}), event-attack range "
                    f"{revision['influence_or_low']:.2f}-"
                    f"{revision['influence_or_high']:.2f}, and exact-event composition."
                ),
            )
        if reports_entry:
            add_requirement(
                checks,
                "entry_capacity_support",
                key,
                contains_context_number(
                    text,
                    r"empirical percentile|percentile|tail",
                    revision["capacity_300_empirical_percentile_pct"],
                    (2,),
                )
                and contains_context_number(
                    text,
                    r"300.{0,30}t/day|at or above",
                    revision["capacity_300_risk_rows_at_or_above"],
                )
                and contains_context_number(
                    text,
                    r"300.{0,60}events?|at\s+or\s+above",
                    revision["capacity_300_events_at_or_above"],
                )
                and all(
                    contains_number(text, revision[field], (2,))
                    for field in (
                        "standardized_risk_24_per_1000",
                        "standardized_risk_60_per_1000",
                        "standardized_risk_120_per_1000",
                    )
                ),
                (
                    "Disclose 300 t/day as an upper-tail contrast and report denser-support "
                    "standardized predictions at 24, 60, and 120 t/day."
                ),
            )
        if reports_entry:
            add_requirement(
                checks,
                "entry_temporal_collinearity",
                key,
                contains_number(text, revision["calendar_elapsed_correlation"], (3, 4))
                and contains_number(text, revision["calendar_vif"], (2,))
                and contains_number(text, revision["elapsed_risk_vif"], (2,))
                and contains_number(text, revision["processing_scale_vif"], (2,))
                and re.search(
                    r"temporal coefficients?.{0,80}not interpreted|not interpret.{0,80}temporal",
                    text,
                    re.IGNORECASE | re.DOTALL,
                )
                is not None,
                "Report temporal collinearity and avoid separate interpretation of calendar and elapsed-risk coefficients.",
            )
        quartiles = adoption["capacity_quartile_counts"]
        if reports_entry:
            add_requirement(
                checks,
                "adoption_capacity_quartile_counts",
                key,
                contains_context_number(
                    text,
                    r"smallest.{0,50}(?:quartile|processing)|Q1",
                    quartiles["Q1 smallest"]["risk_rows"],
                )
                and contains_context_number(
                    text,
                    r"second quartile|Q2",
                    quartiles["Q2"]["risk_rows"],
                )
                and contains_context_number(
                    text,
                    r"third(?: quartile)?|Q3",
                    quartiles["Q3"]["risk_rows"],
                    window=80,
                )
                and contains_context_number(
                    text,
                    r"largest(?: quartile)?|Q4",
                    quartiles["Q4 largest"]["risk_rows"],
                    window=80,
                ),
                (
                    "Report exact capacity-quartile risk rows: "
                    f"{quartiles['Q1 smallest']['risk_rows']:,}, "
                    f"{quartiles['Q2']['risk_rows']:,}, "
                    f"{quartiles['Q3']['risk_rows']:,}, and "
                    f"{quartiles['Q4 largest']['risk_rows']:,}."
                ),
            )
        add_requirement(
            checks,
            "engineering_components",
            key,
            # The thesis uses the plain names; the journal manuscript the technical ones.
            all(
                phrase in prose
                for phrase in (
                    f"uses {components['rows']:,} records from {components['stable_sites']} facility histories",
                    f"on {components['rows']:,} records from {components['stable_sites']} facility histories",
                )
            )
            and all(re.search(rf"{word}\s*[|&].*?[|&]\s*{term}", text) for word, term in (
                ("Generator size", "Installed electrical capacity per unit of processing capacity"),
                ("Generator use", "Capacity factor"),
            ))
            if is_professor_profile
            else re.search(r"generator design intensity", text, re.IGNORECASE) is not None
            and re.search(r"electrical capacity factor", text, re.IGNORECASE) is not None
            and contains_context_number(
                text, r"engineering[- ]valid|engineering checks", components["rows"]
            )
            and contains_context_number(
                text,
                r"stable.{0,30}(?:sites?|lineages?)|\blineages\b",
                components["stable_sites"],
            ),
            (
                "Separate generator design intensity from electrical capacity factor and "
                f"report {components['rows']:,} engineering-valid rows across "
                f"{components['stable_sites']} stable administrative lineages."
            ),
        )
        if is_professor_profile:
            add_requirement(
                checks,
                "capacity_factor_proxy_exceptions",
                key,
                f"Only {components['capacity_factor_above_one']} of the {components['rows']:,} records have generator use above 100%" in prose
                and "The upper limit of 120% allows for mismatches in reporting" in prose
                and "Generator size remains the largest part of every gap" in prose,
                (
                    "Disclose that only "
                    f"{components['capacity_factor_above_one']} retained capacity-factor "
                    "rows exceed 1.00, explain the 1.20 administrative bound, and report "
                    "the conservative-bound stability check."
                ),
            )
        adjusted = revision["adjusted_components"]
        add_requirement(
            checks,
            "raw_installed_capacity_contrasts",
            key,
            contains_context_number(
                text,
                r"Log installed capacity|installed\s+electrical\s+capacity|installed[- ]kW",
                revision["installed_capacity_elasticity"],
                (3,),
            )
            and all(
                contains_number(text, abs(adjusted[label]), (1,))
                for label in (
                    "Installed electrical capacity::Before 1990",
                    "Installed electrical capacity::1990-1999",
                    "Installed electrical capacity::2000-2009",
                    "Electrical capacity factor::Before 1990",
                    "Electrical capacity factor::1990-1999",
                )
            ),
            (
                "Report the raw installed-kW elasticity and the adjusted installed-capacity "
                "and capacity-factor cohort contrasts."
            ),
        )
        common_components = components["common_control_components"]
        add_requirement(
            checks,
            "common_control_component_decomposition",
            key,
            all(
                contains_number(text, common_components[label], (3, 4))
                for label in (
                    "Before 1990::log_design_component",
                    "Before 1990::log_capacity_factor_component",
                    "Before 1990::negative_log_utilization_component",
                    "Before 1990::direct_log_gross_intensity_difference",
                )
            )
            and re.search(
                r"is the same in all four" if is_professor_profile else r"common[- ]control|shared[- ]control",
                prose,
                re.IGNORECASE,
            )
            is not None
            and re.search(
                r"This is arithmetic and not evidence of cause"
                if is_professor_profile
                else r"not causal|not causal mediation|accounting attribution",
                prose,
                re.IGNORECASE,
            )
            is not None,
            (
                "Report the shared-control pre-1990 component identity and distinguish "
                "conditional accounting attribution from causal mediation."
            ),
        )
        # The thesis no longer reports the reported-age diagnostic.
        if not is_professor_profile:
            add_requirement(
                checks,
                "sizing_diagnostic_public_boundary",
                key,
                contains_number(text, components["sizing_age_coefficient"], (3, 4))
                and contains_number(text, components["sizing_age_p_value"], (3, 4))
                and re.search(
                    r"algebra|mechanical|accounting identity",
                    text,
                    re.IGNORECASE,
                )
                is not None,
                (
                    "Report the sizing-adjusted age result and disclose that shared "
                    "component quantities are algebraically or mechanically coupled."
                ),
            )
        if not is_professor_profile:
            add_requirement(
                checks,
                "post_entry_pathway_public_placement",
                key,
                re.search(
                    r"pathway.{0,120}supplement|supplement.{0,120}pathway",
                    text,
                    re.IGNORECASE | re.DOTALL,
                )
                is not None,
                "State that the exploratory pathway comparison is supplemental.",
            )
        if is_professor_profile:
            add_requirement(
                checks,
                "entry_scope_note",
                key,
                re.search(
                    r"does\s+not\s+explain\s+why\s+some\s+facilities\s+add\s+a\s+generator",
                    text,
                    re.IGNORECASE | re.DOTALL,
                )
                is not None,
                "State that the thesis does not explain why some facilities add a generator.",
            )

    if "supplement" in texts:
        text = texts["supplement"]
        add_requirement(
            checks,
            "supplement_identity_audit",
            "supplement",
            all(
                contains_number(text, value)
                for value in (
                    identity["stable_sites"],
                    identity["asset_episodes"],
                    identity["fy2020_official_code_overlap"],
                    identity["fy2020_stable_site_overlap"],
                )
            )
            and re.search(
                r"duplicate stable[- ](?:site|lineage)[- ]years?",
                text,
                re.IGNORECASE,
            )
            is not None,
            (
                "Document identity audit counts, including official/stable FY2019-FY2020 "
                f"overlaps {identity['fy2020_official_code_overlap']}/"
                f"{identity['fy2020_stable_site_overlap']:,} and duplicate lineage-years."
            ),
        )
        add_requirement(
            checks,
            "supplement_raw_provenance",
            "supplement",
            re.search(r"SHA-?256", text, re.IGNORECASE) is not None
            and re.search(
                r"retrieval (?:time|timestamp).{0,80}unavailable",
                text,
                re.IGNORECASE | re.DOTALL,
            )
            is not None
            and re.search(r"schema|header mapping", text, re.IGNORECASE) is not None,
            (
                "Reference SHA-256 raw-file provenance, explicitly unavailable retrieval "
                "timestamps, and workbook schema/header mappings."
            ),
        )
        add_requirement(
            checks,
            "supplement_firth_inference",
            "supplement",
            re.search(r"Firth|Jeffreys[- ]prior", text, re.IGNORECASE) is not None
            and contains_context_number(
                text, r"bootstrap", revision["bootstrap_repetitions"]
            )
            and contains_number(text, revision["scale_or"], (2,))
            and contains_number(text, revision["broad_age_coefficient"], (3, 4))
            and contains_number(text, revision["influence_or_low"], (2,)),
            (
                f"Document the five-parameter Firth model, "
                f"{revision['bootstrap_repetitions']} cluster bootstraps, scale OR "
                f"{revision['scale_or']:.2f}, continuous age, and event influence."
            ),
        )
        add_requirement(
            checks,
            "supplement_component_diagnostic",
            "supplement",
            re.search(r"generator design intensity", text, re.IGNORECASE) is not None
            and re.search(r"electrical capacity factor", text, re.IGNORECASE) is not None
            and contains_number(text, components["sizing_age_p_value"], (3, 4)),
            "Document both engineering components and the non-significant sizing-adjusted age result.",
        )
        add_requirement(
            checks,
            "supplement_turnover_support_and_common_components",
            "supplement",
            contains_number(
                text, fleet["all_record_endpoint_change_pct_points"], (2,)
            )
            and contains_number(
                text, fleet["endpoint_common_change_pct_points"], (2,)
            )
            and contains_number(
                text, revision["capacity_300_empirical_percentile_pct"], (2,)
            )
            and contains_number(text, revision["calendar_vif"], (2,))
            and contains_number(
                text,
                components["common_control_components"][
                    "Before 1990::direct_log_gross_intensity_difference"
                ],
                (3, 4),
            )
            and contains_number(text, components["stable_cohort_lineages"]),
            (
                "Document endpoint composition, entry support and collinearity, the "
                "common-control identity, and stable-cohort sensitivity."
            ),
        )

    if "professor_lineage" in texts:
        text = texts["professor_lineage"]
        add_requirement(
            checks,
            "lineage_current_design",
            "professor_lineage",
            re.search(
                r"stable.{0,30}(?:site|lineage)",
                text,
                re.IGNORECASE | re.DOTALL,
            )
            is not None
            and re.search(r"Firth|Jeffreys[- ]prior", text, re.IGNORECASE) is not None
            and re.search(r"generator design intensity", text, re.IGNORECASE) is not None
            and re.search(r"electrical capacity factor", text, re.IGNORECASE) is not None,
            "Explain the current administrative-lineage, Firth, design-intensity, and capacity-factor design.",
        )
        add_requirement(
            checks,
            "lineage_current_headlines",
            "professor_lineage",
            contains_number(text, fleet["facility_participation_pct"], (1,))
            and contains_number(text, fleet["throughput_coverage_pct"], (1,))
            and contains_number(text, revision["scale_or"], (2,))
            and contains_number(text, revision["scale_or_ci_low"], (2,))
            and contains_number(text, revision["influence_or_low"], (2,))
            and contains_number(text, revision["broad_age_coefficient"], (3, 4))
            and contains_number(text, revision["installed_capacity_elasticity"], (3,))
            and contains_number(text, components["sizing_age_p_value"], (3, 4)),
            (
                "Report current count-volume, reduced-model entry, event-influence, raw-component, "
                "and sizing-diagnostic headline values in the professor lineage packet."
            ),
        )
        add_requirement(
            checks,
            "lineage_red_team_revisions",
            "professor_lineage",
            contains_number(
                text, fleet["all_record_endpoint_change_pct_points"], (2,)
            )
            and contains_number(
                text, fleet["endpoint_common_change_pct_points"], (2,)
            )
            and contains_number(
                text, revision["capacity_300_empirical_percentile_pct"], (2,)
            )
            and contains_number(text, revision["processing_scale_vif"], (2,))
            and contains_number(
                text,
                components["common_control_components"][
                    "Before 1990::direct_log_gross_intensity_difference"
                ],
                (3, 4),
            ),
            "Carry the composition, support, collinearity, and common-control revisions into the professor lineage packet.",
        )

    stale_patterns = [
        (
            "panel_exit_claim",
            r"panel[- ]exit|exit[- ]hazard|exit diagnostic|last observed before FY?2024",
            "Panel-exit evidence is invalid after the official-code regime break and must not remain.",
        ),
        (
            "active_conversion_frame",
            r"active[- ]conversion|active operating conversion",
            "The old active-conversion frame is replaced by the prior-operation sensitivity.",
        ),
        (
            "coded_longitudinal_frame",
            r"coded[- ]asset|coded[- ]panel|coded[- ]generator|coded facilities",
            "Officially coded rows must not be framed as stable longitudinal units.",
        ),
        (
            "stale_exact_event_count",
            r"(?:10,823|10823).{0,100}(?:98 events?|1,911)|(?:98 events?).{0,100}(?:10,823|10823)",
            "The superseded exact-code hazard sample must be removed.",
        ),
        (
            "stale_active_sample",
            r"(?:9,215|9215).{0,100}(?:58 events?|1,663)|(?:1,663).{0,100}(?:9,215|9215)",
            "The superseded active-conversion sample must be removed.",
        ),
        (
            "threshold_dependent_same_episode_claim",
            r"near but above (?:the conventional )?0\.05",
            "The sparse same-episode result must be described as continuity-sensitive, not classified by a fragile threshold.",
        ),
        (
            "unsupported_predeclared_language",
            r"\bpredeclared\b",
            "Analysis bounds and sensitivities were specified but not preregistered as predeclared choices.",
        ),
        (
            "overstated_design_vintage_claim",
            r"evidence establishes.{0,120}design[- ]vintage hierarchy",
            "Reported start-year cohorts cannot establish a verified physical design-vintage hierarchy.",
        ),
    ]

    for key, text in texts.items():
        path = DOCUMENTS[key]
        for pattern_id, pattern, reason in stale_patterns:
            matches = list(re.finditer(pattern, text, flags=re.IGNORECASE | re.DOTALL))
            if not matches:
                checks.append(
                    {
                        "type": "stale_phrase",
                        "id": pattern_id,
                        "document": key,
                        "path": path,
                        "passed": True,
                        "detail": reason,
                    }
                )
                continue
            locations = sorted({text.count("\n", 0, match.start()) + 1 for match in matches})
            checks.append(
                {
                    "type": "stale_phrase",
                    "id": pattern_id,
                    "document": key,
                    "path": path,
                    "passed": False,
                    "detail": f"{reason} Matches at lines {locations[:12]}",
                }
            )

        high_risk_patterns = [
            (
                "official_code_as_stable_id",
                r"(?:official )?(?:facility )?codes?.{0,100}(?:stable|track|identify|link).{0,80}(?:sites?|facilities|longitudinal)|group(?:ed|ing).{0,40}facility_code",
                r"not|cannot|do not|unstable|break|reconstruct|rather than",
                "Official facility codes cannot be asserted as stable longitudinal IDs.",
            ),
            (
                "causal_regression_interpretation",
                r"\b(?:age|capacity|utili[sz]ation|sizing)\b.{0,80}\b(?:causes?|caused|causal effect|leads? to)\b|\b(?:causes?|caused|causal effect)\b.{0,80}\b(?:age|capacity|utili[sz]ation|sizing)\b",
                r"does not|do not|did not|cannot|not a causal|no causal|without causal",
                "Observational regression terms must not be presented as causal effects.",
            ),
        ]
        for pattern_id, pattern, exemption, reason in high_risk_patterns:
            flagged: list[int] = []
            for match in re.finditer(pattern, text, flags=re.IGNORECASE | re.DOTALL):
                context = text[max(0, match.start() - 120) : min(len(text), match.end() + 120)]
                if re.search(exemption, context, flags=re.IGNORECASE | re.DOTALL):
                    continue
                flagged.append(text.count("\n", 0, match.start()) + 1)
            checks.append(
                {
                    "type": "high_risk_claim",
                    "id": pattern_id,
                    "document": key,
                    "path": path,
                    "passed": not flagged,
                    "detail": (
                        reason
                        if not flagged
                        else f"{reason} Matches at lines {sorted(set(flagged))[:12]}"
                    ),
                }
            )
    return checks


def split_results(
    evidence_assertions: list[dict[str, Any]],
    document_checks: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    checks = evidence_assertions + document_checks
    passes = [check for check in checks if check["passed"]]
    failures = [check for check in checks if not check["passed"]]
    return passes, failures


def relative(path: Path | None) -> str:
    if path is None:
        return "n/a"
    return path.relative_to(REPO_ROOT).as_posix()


def write_report(
    metrics: dict[str, Any],
    passes: list[dict[str, Any]],
    failures: list[dict[str, Any]],
) -> None:
    identity = metrics["identity"]
    fleet = metrics["fleet"]
    adoption = metrics["adoption"]
    components = metrics["components"]
    revision = metrics["revision"]
    lines = [
        "# Claim Verification Report",
        "",
        "This report verifies generated evidence first, then checks the manuscript, LaTeX, "
        "supplement, and professor lineage against the resulting canonical metrics.",
        "",
        f"## Result: {'PASS' if not failures else 'FAIL'}",
        "",
        f"- Passed checks: {len(passes)}",
        f"- Failed checks: {len(failures)}",
        "",
        "## Canonical Evidence",
        "",
        f"- Identity: {identity['retained_rows']:,} retained rows from "
        f"{identity['raw_source_rows']:,} raw rows, {identity['stable_sites']:,} stable administrative lineages, "
        f"{identity['asset_episodes']:,} asset episodes, {identity['duplicate_site_year_rows']} duplicate lineage-years.",
        f"- FY2019-FY2020 continuity: {identity['fy2020_official_code_overlap']} official-code overlap "
        f"versus {identity['fy2020_stable_site_overlap']:,} administrative-lineage overlap.",
        f"- FY2009-FY2013 bridge: {identity['fy2009_fy2013_official_code_overlap']} official-code overlap "
        f"versus {identity['fy2009_fy2013_stable_site_overlap']:,} administrative-lineage overlap.",
        f"- FY2024 facility matrix: installed capacity "
        f"{fleet['facility_participation_pct']:.1f}% all/"
        f"{fleet['active_installed_generation_facility_share_pct']:.1f}% active; "
        f"positive output {fleet['positive_output_facility_share_pct']:.1f}% all/"
        f"{fleet['active_positive_output_facility_share_pct']:.1f}% active among "
        f"{fleet['positive_throughput_facilities']} positive-throughput records; "
        f"{fleet['throughput_coverage_pct']:.1f}% throughput coverage, "
        f"{fleet['installed_design_capacity_share_pct']:.1f}% installed design-capacity share.",
        f"- Endpoint composition: all-record installed prevalence rises "
        f"{fleet['all_record_endpoint_change_pct_points']:.2f} points versus "
        f"{fleet['endpoint_common_change_pct_points']:.2f} among "
        f"{fleet['endpoint_common_lineages']} endpoint-common lineages and "
        f"{fleet['same_episode_endpoint_change_pct_points']:.2f} among "
        f"{fleet['same_episode_endpoint_lineages']} same-episode endpoint lineages.",
        f"- Firth entry frames: {adoption['broad_rows']:,}/{adoption['broad_sites']:,}/"
        f"{adoption['broad_events']} broad and {adoption['prior_rows']:,}/"
        f"{adoption['prior_sites']:,}/{adoption['prior_events']} prior-operation and "
        f"{adoption['continuity_rows']:,}/{adoption['continuity_sites']:,}/"
        f"{adoption['continuity_events']} same-episode and "
        f"{adoption['identity_certain_rows']:,}/{adoption['identity_certain_sites']:,}/"
        f"{adoption['identity_certain_events']} identity-certain rows/lineages/events.",
        "- Entry capacity-quartile risk rows: "
        + "/".join(
            f"{adoption['capacity_quartile_counts'][label]['risk_rows']:,}"
            for label in ("Q1 smallest", "Q2", "Q3", "Q4 largest")
        )
        + ".",
        f"- Primary entry inference: revision-frozen five-parameter OR {revision['scale_or']:.2f} "
        f"(95% lineage-bootstrap interval {revision['scale_or_ci_low']:.2f}-"
        f"{revision['scale_or_ci_high']:.2f}) for 300 versus 100 t/day; event attacks "
        f"retain {revision['influence_or_low']:.2f}-{revision['influence_or_high']:.2f}.",
        f"- Extended entry diagnostics: alternative-form ORs "
        f"{revision['functional_form_or_low']:.2f}-{revision['functional_form_or_high']:.2f}; "
        f"leave-one-prefecture ORs {revision['geographic_or_low']:.2f}-"
        f"{revision['geographic_or_high']:.2f}; strict reporting-state OR "
        f"{revision['strict_state_or']:.2f} on {revision['strict_state_events']} events.",
        f"- Standardized annual entry risk: "
        f"{revision['standardized_risk_100_per_1000']:.2f} versus "
        f"{revision['standardized_risk_300_per_1000']:.2f} entries per 1,000 "
        "facility-years at 100 and 300 t/day; flexible temporal-form OR "
        f"{revision['legacy_temporal_or']:.2f} ("
        f"{revision['legacy_temporal_ci_low']:.2f}-"
        f"{revision['legacy_temporal_ci_high']:.2f}).",
        f"- Entry support: 300 t/day is at the "
        f"{revision['capacity_300_empirical_percentile_pct']:.2f}th empirical percentile "
        f"with {revision['capacity_300_risk_rows_at_or_above']} risk rows and "
        f"{revision['capacity_300_events_at_or_above']} events at or above it; "
        f"support-aware risks at 24/60/120 t/day are "
        f"{revision['standardized_risk_24_per_1000']:.2f}/"
        f"{revision['standardized_risk_60_per_1000']:.2f}/"
        f"{revision['standardized_risk_120_per_1000']:.2f} per 1,000.",
        f"- Entry design audit: calendar/elapsed-risk correlation "
        f"{revision['calendar_elapsed_correlation']:.3f}; VIFs "
        f"{revision['calendar_vif']:.2f}/{revision['elapsed_risk_vif']:.2f}, "
        f"versus scale VIF {revision['processing_scale_vif']:.2f}.",
        f"- Components: {components['rows']:,} rows across {components['stable_sites']} stable administrative lineages; "
        f"sizing-adjusted age {components['sizing_age_coefficient']:.4f} "
        f"(p={components['sizing_age_p_value']:.4f}); R-squared "
        f"{components['legacy_r_squared']:.4f} to {components['sizing_r_squared']:.4f}.",
        "- Common-control components: pre-1990 design/factor/negative-utilization "
        f"{components['common_control_components']['Before 1990::log_design_component']:.3f}/"
        f"{components['common_control_components']['Before 1990::log_capacity_factor_component']:.3f}/"
        f"{components['common_control_components']['Before 1990::negative_log_utilization_component']:.3f} "
        "sum to direct log intensity "
        f"{components['common_control_components']['Before 1990::direct_log_gross_intensity_difference']:.3f}.",
        "",
        "## Failures",
        "",
    ]
    if not failures:
        lines.append("- None")
    else:
        for failure in failures:
            path = relative(failure.get("path"))
            lines.append(
                f"- `{failure['type']}::{failure['id']}` [{path}]: {failure['detail']}"
            )
    lines.extend(["", "## Passed Checks", ""])
    for item in passes:
        path = relative(item.get("path"))
        lines.append(f"- `{item['type']}::{item['id']}` [{path}]: {item['detail']}")
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_claim_map(metrics: dict[str, Any]) -> None:
    identity = metrics["identity"]
    fleet = metrics["fleet"]
    adoption = metrics["adoption"]
    components = metrics["components"]
    revision = metrics["revision"]
    lines = [
        "# Claim-to-Evidence Map",
        "",
        "This map identifies the generated artifacts behind the paper's defensible claims. "
        "It does not elevate descriptive associations into causal effects.",
        "",
        "## Raw Sources And Longitudinal Identity",
        "",
        f"Claim: the panel contains {identity['stable_sites']:,} reconstructed stable administrative lineages and "
        f"{identity['asset_episodes']:,} asset episodes; official codes are not persistent across "
        "the FY2019-FY2020 regime break. Across FY2009-FY2013, "
        f"{identity['fy2009_fy2013_official_code_overlap']} official codes overlap while "
        f"{identity['fy2009_fy2013_stable_site_overlap']:,} administrative lineages are linked.",
        "",
        "Evidence: `output/raw_data_manifest.csv`, `output/raw_workbook_schema_map.csv`, "
        "`output/raw_data_provenance.md`, `data/processed/facility_identity_crosswalk.csv`, "
        "`output/facility_identity_audit.md`, and `output/identity_low_margin_links.csv`.",
        "",
        "## Fleet Coverage And Endpoint Composition",
        "",
        f"Claim: installed capacity appears in {fleet['facility_participation_pct']:.1f}% "
        f"of all records and {fleet['active_installed_generation_facility_share_pct']:.1f}% "
        "of positive-throughput records; positive output appears in "
        f"{fleet['positive_output_facility_share_pct']:.1f}% and "
        f"{fleet['active_positive_output_facility_share_pct']:.1f}%, respectively. "
        "Positive-output facilities handle "
        f"{fleet['throughput_coverage_pct']:.1f}% of recorded throughput; installed-generation "
        f"facilities hold {fleet['installed_design_capacity_share_pct']:.1f}% of waste-processing "
        "design capacity. From FY2005 to FY2024, all-record installed prevalence "
        f"rises {fleet['all_record_endpoint_change_pct_points']:.2f} points, compared "
        f"with {fleet['endpoint_common_change_pct_points']:.2f} among "
        f"{fleet['endpoint_common_lineages']} endpoint-common lineages and "
        f"{fleet['same_episode_endpoint_change_pct_points']:.2f} among "
        f"{fleet['same_episode_endpoint_lineages']} endpoint-common same-episode lineages.",
        "",
        "Evidence: `output/fleet_decomposition.csv`, `output/fleet_turnover_decomposition.csv`, "
        "`output/fleet_turnover_decomposition.md`, `output/fy2024_fleet_segments.csv`, "
        "and `output/fleet_decomposition.md`.",
        "",
        "## First Reported Installed-Generation Capacity",
        "",
        f"Claim: Firth bias-reduced hazards use {adoption['broad_events']} exact-year events in "
        f"the broad frame, {adoption['prior_events']} following positive prior-lineage "
        f"operation, and {adoption['continuity_events']} in the same-episode sensitivity. "
        f"The identity-certain sensitivity retains {adoption['identity_certain_events']} "
        "events after excluding every lineage containing an accepted uncertain link. "
        f"The revision-frozen five-parameter primary 300-versus-100 t/day OR is "
        f"{revision['scale_or']:.2f} (95% lineage-bootstrap interval "
        f"{revision['scale_or_ci_low']:.2f}-{revision['scale_or_ci_high']:.2f}). "
        f"Event attacks retain {revision['influence_or_low']:.2f}-"
        f"{revision['influence_or_high']:.2f}; alternative capacity transforms retain "
        f"{revision['functional_form_or_low']:.2f}-{revision['functional_form_or_high']:.2f}; "
        f"and leave-one-event-prefecture fits retain {revision['geographic_or_low']:.2f}-"
        f"{revision['geographic_or_high']:.2f}. Standardized annual entry is "
        f"{revision['standardized_risk_100_per_1000']:.2f} versus "
        f"{revision['standardized_risk_300_per_1000']:.2f} per 1,000 facility-years; "
        f"the flexible temporal-form OR is {revision['legacy_temporal_or']:.2f}. "
        f"The 300-t/day level is at the {revision['capacity_300_empirical_percentile_pct']:.2f}th "
        f"empirical percentile, with {revision['capacity_300_risk_rows_at_or_above']} risk rows "
        f"and {revision['capacity_300_events_at_or_above']} events at or above it; "
        f"predictions at 24/60/120 t/day are {revision['standardized_risk_24_per_1000']:.2f}/"
        f"{revision['standardized_risk_60_per_1000']:.2f}/"
        f"{revision['standardized_risk_120_per_1000']:.2f} per 1,000. "
        "The nested frames and diagnostics are "
        "not interpreted as independent equivalence tests.",
        "",
        "Evidence: `output/revised_entry_results.csv`, "
        "`output/revised_entry_bootstrap.csv`, `output/revised_entry_influence.csv`, "
        "`output/revised_entry_robustness.csv`, `output/entry_standardized_risk.csv`, "
        "`output/entry_capacity_support.csv`, `output/entry_design_diagnostics.csv`, "
        "`output/entry_specification_summary.csv`, `output/entry_sample_flow.csv`, "
        "`output/entry_state_audit.csv`, and "
        "`output/scientific_revision_results.md`. The earlier eleven-parameter estimates "
        "remain labeled sensitivity evidence in `output/adoption_results.md`.",
        "",
        "## Generator Design And Annual Operation",
        "",
        f"Claim: the primary generator analysis separates generator design intensity from "
        f"electrical capacity factor on {components['rows']:,} engineering-valid rows across "
        f"{components['stable_sites']} stable administrative lineages. After generator "
        f"sizing is added, the age coefficient is {components['sizing_age_coefficient']:.4f} "
        f"(p={components['sizing_age_p_value']:.4f}); model R-squared changes from "
        f"{components['legacy_r_squared']:.4f} to {components['sizing_r_squared']:.4f}. "
        f"Only {components['capacity_factor_above_one']} retained capacity-factor rows "
        "exceed 1.00 under the audited 1.20 administrative bound.",
        "Under identical controls, the pre-1990 design, capacity-factor, and "
        "negative-utilization components are "
        f"{components['common_control_components']['Before 1990::log_design_component']:.3f}, "
        f"{components['common_control_components']['Before 1990::log_capacity_factor_component']:.3f}, and "
        f"{components['common_control_components']['Before 1990::negative_log_utilization_component']:.3f}; "
        "they sum exactly to the direct log gross-intensity gap of "
        f"{components['common_control_components']['Before 1990::direct_log_gross_intensity_difference']:.3f}.",
        "",
        "Evidence: `output/generator_component_results.csv`, "
        "`output/common_control_component_decomposition.csv`, "
        "`output/table2_generator_components_by_cohort.md`, `output/figure3_persistence.csv`, "
        "and `output/regression_results.md`.",
        "",
        "## Prohibited Interpretations",
        "",
        "- Do not infer closure or exit from disappearance of an official facility code.",
        "- Do not treat the prior-operation sensitivity as a separately identified active-conversion process.",
        "- Do not interpret a blank installed-capacity field as verified physical absence.",
        "- Do not label gross MWh/t as net efficiency, useful heat, R1 efficiency, or lifecycle benefit.",
        "- Do not present age or waste-processing utilization as independent gross-performance effects after generator sizing.",
    ]
    CLAIM_MAP_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    metrics, evidence_assertions = build_metrics()
    document_checks = build_document_checks(metrics)
    passes, failures = split_results(evidence_assertions, document_checks)
    write_report(metrics, passes, failures)
    write_claim_map(metrics)

    manifest_inputs = [
        "output/raw_data_manifest.csv",
        "output/raw_workbook_schema_map.csv",
        "output/raw_data_provenance.md",
        "data/processed/incineration_panel_identified.csv",
        "data/processed/facility_identity_crosswalk.csv",
        "output/facility_identity_audit.md",
        "output/identity_low_margin_links.csv",
        "output/fleet_decomposition.csv",
        "output/fleet_turnover_decomposition.csv",
        "output/fy2024_fleet_segments.csv",
        "output/figure2_transition_effects.csv",
        "output/adoption_bootstrap_coefficients.csv",
        "output/adoption_pathway_audit.csv",
        "output/revised_entry_results.csv",
        "output/revised_entry_bootstrap.csv",
        "output/revised_entry_influence.csv",
        "output/revised_entry_robustness.csv",
        "output/entry_standardized_risk.csv",
        "output/entry_capacity_support.csv",
        "output/entry_design_diagnostics.csv",
        "output/entry_specification_summary.csv",
        "output/entry_sample_flow.csv",
        "output/entry_state_audit.csv",
        "output/adoption_event_composition.csv",
        "output/post_adoption_bridge.csv",
        "output/post_adoption_trajectories.csv",
        "output/generator_component_results.csv",
        "output/common_control_component_decomposition.csv",
        "output/regression_results.md",
        "output/robustness_component_results.csv",
        "output/data_quality_sample_flow.csv",
        "output/data_quality_engineering_bounds.csv",
        "output/data_quality_official_code_duplicates.csv",
        "output/identifier_overlap_by_year.csv",
        "output/identifier_gap_bridges.csv",
        "output/identifier_duplicates_by_year.csv",
    ]
    manifest_inputs.extend(
        f"output/manifests/{stage}.json" for stage in CORE_STAGES
    )
    manifest_inputs.extend(
        relative(path) for path in DOCUMENTS.values() if path.exists()
    )
    manifest_path = write_stage_manifest(
        "08_verify_claims",
        inputs=manifest_inputs,
        outputs=["output/claim_verification.md", "output/claim_evidence_map.md"],
        metadata={
            "passed_checks": len(passes),
            "failed_checks": len(failures),
            "failure_ids": [f"{item['type']}::{item['id']}" for item in failures],
            "source_manifest_python": metrics["python_versions"],
            "documents_checked": [
                relative(path) for path in DOCUMENTS.values() if path.exists()
            ],
        },
    )

    print(f"Claim verification report: {REPORT_PATH}")
    print(f"Claim-to-evidence map: {CLAIM_MAP_PATH}")
    print(f"Stage manifest: {manifest_path}")
    if failures:
        print("\nCLAIM VERIFICATION FAILED\n")
        for item in failures:
            path = relative(item.get("path"))
            print(f"- {item['type']}::{item['id']} [{path}]: {item['detail']}")
        raise SystemExit(1)
    print("\nCLAIM VERIFICATION PASSED")


if __name__ == "__main__":
    main()
