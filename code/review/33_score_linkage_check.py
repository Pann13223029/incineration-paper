#!/usr/bin/env python3
"""Score the completed two-reviewer linkage worksheet against the answer key.

Reports completion, inter-reviewer agreement with Cohen's kappa, each
reviewer's agreement with the algorithm's accepted links, and every pair that
needs adjudication. Run 02c_build_linkage_validation_packet.py first if
output/linkage_validation_key.csv is missing.
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

import pandas as pd


REPO_ROOT = Path(__file__).resolve().parents[2]
WORKSHEET = REPO_ROOT / "paper" / "notes" / "review" / "linkage-check" / "linkage-check-worksheet.xlsx"
KEY = REPO_ROOT / "output" / "linkage_validation_key.csv"
IDENTIFIED = REPO_ROOT / "data" / "processed" / "incineration_panel_identified.csv"
RESULTS = WORKSHEET.with_name("linkage-check-results.md")

HEADER_ROW = 5
SAME = "same administrative facility history"
RESET = "same lineage but probable asset/configuration reset"
DIFFERENT = "different facility history"
UNSURE = "indeterminate from available evidence"


def read_reviewer(path: Path, sheet: str) -> pd.Series:
    frame = pd.read_excel(path, sheet_name=sheet, header=HEADER_ROW - 1, dtype=str)
    frame = frame.dropna(subset=["Pair ID"])
    return frame.set_index("Pair ID")["Decision"].str.strip()


def algorithm_view(pair_ids: pd.Index) -> pd.Series:
    """The algorithm accepted every packet link; mark episode crossings as resets."""
    key = pd.read_csv(KEY, dtype=str).set_index("validation_pair_id").loc[pair_ids]
    episodes = pd.read_csv(
        IDENTIFIED, dtype=str, usecols=["source_record_id", "asset_episode_id"]
    ).set_index("source_record_id")["asset_episode_id"]
    prior_episode = key["identity_predecessor_record_id"].map(episodes)
    crosses = prior_episode.ne(key["asset_episode_id"])
    return crosses.map({True: RESET, False: SAME}), key


def cohen_kappa(a: pd.Series, b: pd.Series) -> float | None:
    both = a.notna() & b.notna()
    a, b = a[both], b[both]
    if len(a) == 0:
        return None
    observed = (a == b).mean()
    categories = set(a) | set(b)
    expected = sum((a == c).mean() * (b == c).mean() for c in categories)
    return None if expected == 1 else (observed - expected) / (1 - expected)


def supports_link(decision: pd.Series) -> pd.Series:
    return decision.isin([SAME, RESET])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worksheet", type=Path, default=WORKSHEET)
    parser.add_argument("--out", type=Path, default=RESULTS)
    args = parser.parse_args()

    a = read_reviewer(args.worksheet, "Reviewer A")
    b = read_reviewer(args.worksheet, "Reviewer B").reindex(a.index)
    algorithm, key = algorithm_view(a.index)
    n = len(a)
    both = a.notna() & b.notna()
    kappa = cohen_kappa(a, b)

    lines = [
        "# Linkage Check Results",
        "",
        f"Scored on {date.today():%d %B %Y} from `{args.worksheet.name}`.",
        "",
        "## Completion",
        "",
        f"- Pairs: {n} (35 modeled-event links and 16 accepted uncertain links)",
        f"- Completed by Reviewer A: {a.notna().sum()}",
        f"- Completed by Reviewer B: {b.notna().sum()}",
        f"- Completed by both: {both.sum()}",
        "",
        "## Inter-reviewer agreement",
        "",
        f"- Same decision: {(a[both] == b[both]).sum()} of {both.sum()}"
        + (f" ({(a[both] == b[both]).mean():.1%})" if both.any() else ""),
        f"- Cohen's kappa: {kappa:.2f}" if kappa is not None else "- Cohen's kappa: not available",
        "  (kappa is low whenever almost every answer falls in one category, so report it "
        "alongside raw agreement)",
        f"- Agree on whether the link is valid (same history or reset vs not): "
        f"{(supports_link(a[both]) == supports_link(b[both])).sum()} of {both.sum()}",
        "",
        "## Agreement with the algorithm",
        "",
        "The algorithm accepted every link in this sample. A reviewer supports a link when the "
        "decision is 'same administrative facility history' or 'same lineage but probable "
        "asset/configuration reset'.",
        "",
    ]
    for name, decisions in (("Reviewer A", a), ("Reviewer B", b)):
        done = decisions.notna()
        support = supports_link(decisions[done])
        exact = (decisions[done] == algorithm[done]).sum()
        lines.append(
            f"- {name}: supports {support.sum()} of {done.sum()} links; "
            f"matches the algorithm's same-history/reset label on {exact}; "
            f"rejects {(decisions[done] == DIFFERENT).sum()}; indeterminate {(decisions[done] == UNSURE).sum()}"
        )

    flagged = a.index[
        (both & (a != b)) | (a == DIFFERENT) | (b == DIFFERENT)
    ]
    lines += ["", "## Pairs to adjudicate", ""]
    if len(flagged) == 0:
        lines.append("None.")
    else:
        lines += ["| Pair | Reviewer A | Reviewer B | Modeled event | Uncertain link |", "|:--|:--|:--|:--|:--|"]
        for pair in flagged:
            lines.append(
                f"| {pair} | {a.get(pair, '') or ''} | {b.get(pair, '') or ''} | "
                f"{key.loc[pair, 'modeled_event_link']} | {key.loc[pair, 'identity_match_uncertain']} |"
            )
    lines += [
        "",
        "Resolve each listed pair with a municipal or Ministry source and record the final "
        "decision here. If any modeled-event link is rejected, rerun the entry model without "
        "that event before describing the lineages as independently reviewed.",
    ]
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Results: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
