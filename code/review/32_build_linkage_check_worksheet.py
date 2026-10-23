#!/usr/bin/env python3
"""Build a two-reviewer Excel worksheet for the 51 highest-risk lineage links.

The worksheet covers every modeled-event link and every accepted uncertain link
from the blinded validation packet. Stratum flags, scores, and algorithm
decisions stay hidden; 33_score_linkage_check.py compares the completed sheets
with the answer key afterwards.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation


REPO_ROOT = Path(__file__).resolve().parents[2]
PACKET = REPO_ROOT / "output" / "linkage_validation_packet.csv"
OUT_DIR = REPO_ROOT / "paper" / "notes" / "review" / "linkage-check"
OUT = OUT_DIR / "linkage-check-worksheet.xlsx"

DECISIONS = [
    "same administrative facility history",
    "same lineage but probable asset/configuration reset",
    "different facility history",
    "indeterminate from available evidence",
]
CONFIDENCE = ["high", "medium", "low"]

# (label, packet field suffix); each becomes a prior/current column pair.
FIELDS = [
    ("Fiscal year", "fiscal_year"),
    ("Prefecture", "prefecture"),
    ("Municipality code", "muni_code"),
    ("Facility code", "facility_code"),
    ("Facility name", "facility_name"),
    ("Start year", "year_started"),
    ("Capacity (t/day)", "capacity_t_day"),
    ("Furnaces", "n_furnaces"),
    ("Furnace type", "furnace_type"),
    ("Operation mode", "operation_mode"),
    ("Facility type", "facility_type"),
]

FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="DDEBF0")
INPUT_FILL = PatternFill("solid", fgColor="FFF2B3")
DIFF_FILL = PatternFill("solid", fgColor="F8CBAD")
THIN = Side(style="thin", color="B7C3CC")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

HEADER_ROW = 5
FIRST_ROW = HEADER_ROW + 1


def clean(value: object) -> str:
    if pd.isna(value):
        return ""
    text = str(value).strip()
    return text[:-2] if text.endswith(".0") else text


def select_pairs() -> pd.DataFrame:
    packet = pd.read_csv(PACKET, dtype=str)
    chosen = packet[
        (packet["modeled_event_link"] == "True")
        | (packet["identity_match_uncertain"] == "True")
    ].copy()
    # Deterministic shuffle so the two strata are not grouped together.
    chosen["_order"] = chosen["validation_pair_id"].map(
        lambda pair: hashlib.sha256(f"linkage-check:{pair}".encode()).hexdigest()
    )
    return chosen.sort_values("_order").drop(columns="_order").reset_index(drop=True)


def style_cell(cell, *, bold: bool = False, fill: PatternFill | None = None, wrap: bool = True) -> None:
    cell.font = Font(name=FONT, size=10, bold=bold)
    cell.alignment = Alignment(wrap_text=wrap, vertical="top")
    cell.border = BORDER
    if fill is not None:
        cell.fill = fill


def write_reviewer_sheet(workbook: Workbook, title: str, pairs: pd.DataFrame) -> None:
    sheet = workbook.create_sheet(title)
    last_row = FIRST_ROW + len(pairs) - 1
    sheet["A1"] = f"Linkage check: {title}"
    sheet["A1"].font = Font(name=FONT, size=14, bold=True)
    sheet["A2"] = (
        "Fill only the yellow columns. Orange cells mark fields that differ between "
        "the prior and current record. Decide independently; do not look at the "
        "other reviewer's sheet until both are complete."
    )
    sheet["A3"] = "Reviewer name:"
    sheet["B3"].fill = INPUT_FILL
    for ref in ("A2", "A3"):
        sheet[ref].font = Font(name=FONT, size=10)

    headers = ["Pair ID"]
    for label, _ in FIELDS:
        headers += [f"{label} (prior)", f"{label} (current)"]
    headers += ["Decision", "Confidence", "Notes / evidence"]
    for col, header in enumerate(headers, start=1):
        cell = sheet.cell(row=HEADER_ROW, column=col, value=header)
        style_cell(cell, bold=True, fill=INPUT_FILL if col > len(headers) - 3 else HEADER_FILL)

    for offset, pair in pairs.iterrows():
        row = FIRST_ROW + offset
        values = [pair["validation_pair_id"]]
        for _, field in FIELDS:
            values += [clean(pair[f"prior_{field}"]), clean(pair[f"current_{field}"])]
        for col, value in enumerate(values, start=1):
            cell = sheet.cell(row=row, column=col, value=value)
            cell.number_format = "@"
            style_cell(cell)
        for col in range(len(values) + 1, len(headers) + 1):
            style_cell(sheet.cell(row=row, column=col), fill=INPUT_FILL)

    decision_col = get_column_letter(len(headers) - 2)
    confidence_col = get_column_letter(len(headers) - 1)
    decision_list = DataValidation(
        type="list", formula1=f"=Lists!$A$2:$A${len(DECISIONS) + 1}", allow_blank=True
    )
    confidence_list = DataValidation(
        type="list", formula1=f"=Lists!$B$2:$B${len(CONFIDENCE) + 1}", allow_blank=True
    )
    sheet.add_data_validation(decision_list)
    sheet.add_data_validation(confidence_list)
    decision_list.add(f"{decision_col}{FIRST_ROW}:{decision_col}{last_row}")
    confidence_list.add(f"{confidence_col}{FIRST_ROW}:{confidence_col}{last_row}")

    # Highlight differing fields, skipping fiscal year (it always differs).
    for index in range(1, len(FIELDS)):
        prior = get_column_letter(2 + 2 * index)
        current = get_column_letter(3 + 2 * index)
        sheet.conditional_formatting.add(
            f"{prior}{FIRST_ROW}:{current}{last_row}",
            FormulaRule(
                formula=[f"TRIM(${prior}{FIRST_ROW})<>TRIM(${current}{FIRST_ROW})"],
                fill=DIFF_FILL,
            ),
        )

    sheet.column_dimensions["A"].width = 9
    for col in range(2, len(headers) - 2):
        sheet.column_dimensions[get_column_letter(col)].width = 11
    for index, (_, field) in enumerate(FIELDS):
        if field == "facility_name":
            for col in (2 + 2 * index, 3 + 2 * index):
                sheet.column_dimensions[get_column_letter(col)].width = 24
    sheet.column_dimensions[decision_col].width = 34
    sheet.column_dimensions[confidence_col].width = 12
    sheet.column_dimensions[get_column_letter(len(headers))].width = 40
    sheet.freeze_panes = f"B{FIRST_ROW}"


def write_instructions(workbook: Workbook, example: pd.Series) -> None:
    sheet = workbook.active
    sheet.title = "Instructions"
    lines = [
        ("Linkage check: 51 highest-risk links", True),
        ("", False),
        ("Purpose", True),
        ("The thesis links annual Ministry records into facility histories. Each row shows two "
         "records the algorithm linked: a prior-year record and a current-year record. You judge "
         "whether they describe the same facility history.", False),
        ("", False),
        ("Steps", True),
        ("1. Two people each fill one sheet ('Reviewer A' or 'Reviewer B'), working independently.", False),
        ("2. For every row, choose a Decision and a Confidence from the drop-down lists, and add a "
         "short note on the evidence you used.", False),
        ("3. Use only the fields shown, plus public municipal or Ministry web pages if needed. Put "
         "any URL in the notes.", False),
        ("4. When both sheets are complete, run: .venv/bin/python code/review/33_score_linkage_check.py", False),
        ("5. Agree a final decision for every pair the script lists as a disagreement.", False),
        ("", False),
        ("Legend", True),
        ("Yellow cells: fill these in. Orange cells: the field differs between the prior and "
         "current record. Grey-blue headers: data, do not edit.", False),
        ("", False),
        ("Decisions", True),
        ("same administrative facility history: the same continuing facility or site.", False),
        ("same lineage but probable asset/configuration reset: same site, but a rebuild or "
         "replacement (for example, a new start year or a large capacity change).", False),
        ("different facility history: the two records describe different facilities.", False),
        ("indeterminate from available evidence: the fields cannot settle it.", False),
        ("", False),
        ("Example (not part of the 51 pairs)", True),
    ]
    for row, (text, bold) in enumerate(lines, start=1):
        cell = sheet.cell(row=row, column=1, value=text)
        cell.font = Font(name=FONT, size=14 if row == 1 else 10, bold=bold)
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    sheet.column_dimensions["A"].width = 110

    start = len(lines) + 1
    example_rows = [
        ("Pair", example["validation_pair_id"]),
        ("Prior record", f"FY{clean(example['prior_fiscal_year'])} · {clean(example['prior_facility_name'])} · "
         f"code {clean(example['prior_facility_code'])} · start {clean(example['prior_year_started'])} · "
         f"{clean(example['prior_capacity_t_day'])} t/day"),
        ("Current record", f"FY{clean(example['current_fiscal_year'])} · {clean(example['current_facility_name'])} · "
         f"code {clean(example['current_facility_code'])} · start {clean(example['current_year_started'])} · "
         f"{clean(example['current_capacity_t_day'])} t/day"),
        ("Decision", "same administrative facility history"),
        ("Confidence", "high"),
        ("Notes / evidence", "Name changed slightly; code, municipality, start year, capacity and "
         "furnaces identical."),
    ]
    for offset, (label, value) in enumerate(example_rows):
        sheet.cell(row=start + offset, column=1, value=f"{label}: {value}").font = Font(name=FONT, size=10)


def write_lists(workbook: Workbook) -> None:
    sheet = workbook.create_sheet("Lists")
    sheet["A1"], sheet["B1"] = "Decision", "Confidence"
    for row, value in enumerate(DECISIONS, start=2):
        sheet.cell(row=row, column=1, value=value)
    for row, value in enumerate(CONFIDENCE, start=2):
        sheet.cell(row=row, column=2, value=value)
    for cell in sheet[1]:
        cell.font = Font(name=FONT, size=10, bold=True)
    sheet.column_dimensions["A"].width = 52
    sheet.sheet_state = "hidden"


def write_summary(workbook: Workbook, n_pairs: int, decision_col: str) -> None:
    sheet = workbook.create_sheet("Summary")
    last = FIRST_ROW + n_pairs - 1
    a = f"'Reviewer A'!${decision_col}${FIRST_ROW}:${decision_col}${last}"
    b = f"'Reviewer B'!${decision_col}${FIRST_ROW}:${decision_col}${last}"
    sheet["A1"] = "Summary (updates automatically)"
    sheet["A1"].font = Font(name=FONT, size=14, bold=True)
    rows = [
        ("Pairs in worksheet", n_pairs),
        ("Completed by Reviewer A", f"=COUNTA({a})"),
        ("Completed by Reviewer B", f"=COUNTA({b})"),
        ("Completed by both", f"=SUMPRODUCT(--({a}<>\"\"),--({b}<>\"\"))"),
        ("Same decision (both completed)", f"=SUMPRODUCT(--({a}<>\"\"),--({a}={b}))"),
        ("Raw agreement", "=IF(B5=0,\"\",B6/B5)"),
    ]
    for offset, (label, value) in enumerate(rows, start=2):
        sheet.cell(row=offset, column=1, value=label).font = Font(name=FONT, size=10)
        cell = sheet.cell(row=offset, column=2, value=value)
        cell.font = Font(name=FONT, size=10)
    sheet["B7"].number_format = "0.0%"
    sheet["A9"] = "Decision"
    sheet["B9"] = "Reviewer A"
    sheet["C9"] = "Reviewer B"
    for ref in ("A9", "B9", "C9"):
        sheet[ref].font = Font(name=FONT, size=10, bold=True)
        sheet[ref].fill = HEADER_FILL
    for offset, decision in enumerate(DECISIONS, start=10):
        sheet.cell(row=offset, column=1, value=decision).font = Font(name=FONT, size=10)
        sheet.cell(row=offset, column=2, value=f"=COUNTIF({a},A{offset})").font = Font(name=FONT, size=10)
        sheet.cell(row=offset, column=3, value=f"=COUNTIF({b},A{offset})").font = Font(name=FONT, size=10)
    note = 10 + len(DECISIONS) + 1
    sheet.cell(row=note, column=1, value=(
        "Cohen's kappa and agreement with the algorithm's links are computed by "
        "code/review/33_score_linkage_check.py, so the algorithm's answers stay hidden "
        "while you review."
    )).font = Font(name=FONT, size=10, italic=True)
    sheet.column_dimensions["A"].width = 52
    sheet.column_dimensions["B"].width = 14
    sheet.column_dimensions["C"].width = 14


def main() -> int:
    pairs = select_pairs()
    packet = pd.read_csv(PACKET, dtype=str)
    example = packet[packet["validation_pair_id"] == "LV0001"].iloc[0]
    workbook = Workbook()
    write_instructions(workbook, example)
    write_reviewer_sheet(workbook, "Reviewer A", pairs)
    write_reviewer_sheet(workbook, "Reviewer B", pairs)
    write_lists(workbook)
    decision_col = get_column_letter(1 + 2 * len(FIELDS) + 1)
    write_summary(workbook, len(pairs), decision_col)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    workbook.save(OUT)
    print(f"Worksheet: {OUT} ({len(pairs)} pairs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
