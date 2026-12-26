#!/usr/bin/env python3
"""Build the graduation thesis for Moodle submission.

The thesis text lives in `paper/manuscript/professor/paper.md` (Word route) and
`paper.tex` (PDF route). This build does not rewrite that text. It stamps the
title-page date, checks the text, copies both files to the submission folder,
and builds the Word and PDF files from them.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from datetime import date
from pathlib import Path

import thesis_word_layout


ROOT = Path(__file__).resolve().parents[2]
SOURCE_DIR = ROOT / "paper" / "manuscript" / "professor"
SOURCE_MD = SOURCE_DIR / "paper.md"
SOURCE_TEX = SOURCE_DIR / "paper.tex"
TEMPLATE_DOCX = Path(
    os.environ.get(
        "GRADUATION_THESIS_TEMPLATE",
        Path.home() / "Downloads" / "research_paper_template-4.docx",
    )
)
OUT_DIR = ROOT / "paper" / "submission" / "graduation-research-ii"
OUT_MD = OUT_DIR / "assignment-thesis.md"
OUT_TEX = OUT_DIR / "assignment-thesis.tex"
OUT_DOCX = OUT_DIR / "assignment-thesis.docx"
OUT_PDF = OUT_DIR / "assignment-thesis.pdf"
EXAMINER_CSV = ROOT / "output" / "examiner_sensitivities.csv"
REVIEW_ROBUSTNESS_CSV = ROOT / "output" / "review_cohort_gap_robustness.csv"
REVIEW_SIZES_CSV = ROOT / "output" / "review_endpoint_group_sizes.csv"
REVIEW_THERMAL_CSV = ROOT / "output" / "review_thermal_check.csv"

# Title-page date: the build date unless THESIS_DATE is set, e.g. "15 January 2027".
THESIS_DATE = os.environ.get("THESIS_DATE") or f"{date.today().day} {date.today():%B %Y}"

# Only the figures the two-question thesis shows; the entry figures (sample flow,
# entry support, post-entry pathways) belong to the cut RQ2 and are not rebuilt here.
FIGURE_SCRIPTS = [
    ROOT / "paper" / "figures" / "build_thesis_shares.py",
    ROOT / "paper" / "figures" / "build_thesis_cohort_components.py",
]

# APU's plagiarism policy treats unacknowledged AI assistance as plagiarism, so
# the submitted thesis must keep the author's generative-AI declaration.
REQUIRED_VISIBLE_PATTERNS = {
    "generative-AI declaration": r"During the preparation of this thesis, the author used",
}

BANNED_VISIBLE_PATTERNS = {
    "internal revision language": r"revision-frozen|internally frozen|"
    r"model-decision memo|memo-continuity|checked-in parser",
    "repository workflow": r"github\.com|public repository|repository history|"
    r"without consulting external files",
    "audience-side drafting note": r"professor discussion|professor or later reviewer",
    "draft-history language": r"professor-facing|model\s+decision record|"
    r"earlier 11-parameter",
    "editing artifact": r"a outstanding|primary primary|outstanding outstanding",
}

RELATED_WORK_TITLE = "Relation to prior research"
MIN_RELATED_WORK_WORDS = 100

# The first-entry question was dropped in October 2026 on Prof. Han Ji's
# advice; the professor sources now ask two questions (coverage; generator
# sizing). The entry-model code and outputs stay in the repository but are not
# reported. This guard stops the build if entry material comes back.
# "Table B.1" left the list in December 2026: that number now belongs to the
# FY2024 records table.
ENTRY_LEFTOVERS = (
    "Firth", "RQ3", "odds ratio", "first-entry", "risk set", "entry model",
    "transition inferences", "first entry", "first reported entry", "Figure 3",
    "entry-specifications", "fig:entry", "fig:pathways", "tab:appendix-entry",
)


def check_no_entry_material(text: str, fmt: str) -> str:
    flat = re.sub(r"\s+", " ", text)
    found = [w for w in ENTRY_LEFTOVERS if w.lower() in flat.lower()]
    if found:
        where = [flat[max(0, flat.lower().index(w.lower()) - 120): flat.lower().index(w.lower()) + 60]
                 for w in found]
        raise ValueError(f"Entry material in the {fmt} thesis: {found}\n" + "\n---\n".join(where))
    return text


def validate_visible_language(label: str, text: str) -> None:
    failures = []
    # Search with line wraps removed, so a wrapped phrase cannot slip through.
    flat = re.sub(r"\s+", " ", text)
    for name, pattern in BANNED_VISIBLE_PATTERNS.items():
        match = re.search(pattern, flat, flags=re.IGNORECASE)
        if match:
            failures.append(f"{name}: {match.group(0)!r}")
    for name, pattern in REQUIRED_VISIBLE_PATTERNS.items():
        if not re.search(pattern, flat):
            failures.append(f"missing {name}")
    if failures:
        raise ValueError(f"{label} fails assignment language checks: {failures}")


def validate_examiner_numbers(label: str, text: str) -> None:
    """Fail when the fleet-composition split in the text drifts from output/examiner_sensitivities.csv.

    The entry-model rows of that file belong to the cut RQ2 and are not reported here.
    """
    import csv

    with open(EXAMINER_CSV, encoding="utf-8") as handle:
        rows = {row["check"]: row for row in csv.DictReader(handle)}
    flat = re.sub(r"\s+", " ", text)
    expected = [
        f"{float(rows[f'Composition: {part} (points)']['value']):.2f}"
        for part in ("total change", "continuing lineages", "appearing records", "disappearing records")
    ]
    missing = [value for value in expected if value not in flat]
    if missing:
        raise SystemExit(f"{label}: composition numbers do not match {EXAMINER_CSV.name}: {missing}")


def validate_review_numbers(label: str, text: str) -> None:
    """Fail when Table 3's capacity column or Appendix Tables A.2 and A.3 drift from the review outputs."""
    import csv

    def load(path: Path) -> list[dict[str, str]]:
        with open(path, encoding="utf-8") as handle:
            return list(csv.DictReader(handle))

    flat = re.sub(r"\s+", " ", text).replace("\\%", "%").replace("--", "-").replace("$-$", "-")
    expected: list[str] = []
    for row in load(REVIEW_ROBUSTNESS_CSV):
        expected.append(f"{float(row['total_gap']):.2f} ({float(row['generator_size_part']):.2f})")
    for row in load(REVIEW_THERMAL_CSV):
        if row["sample"] == "Records with a plausible heating value":
            expected.append(f"{float(row['conversion_ratio_part']):.3f}")
            expected.append(f"{float(row['heating_value_part']):.3f}")
    for row in load(REVIEW_SIZES_CSV):
        expected.append(f"{float(row['median_t_day']):g}")
    missing = sorted({value for value in expected if value not in flat})
    if missing:
        raise SystemExit(f"{label}: review-check numbers do not match output/review_*.csv: {missing}")


def pandoc_binary() -> str:
    executable = shutil.which("pandoc")
    if executable:
        return executable
    try:
        import pypandoc
    except ImportError as exc:
        raise SystemExit(
            "Pandoc is unavailable. Install pypandoc_binary in the project venv."
        ) from exc
    return str(pypandoc.get_pandoc_path())


def tectonic_binary() -> str:
    executable = shutil.which("tectonic")
    if executable:
        return executable
    local = Path.home() / ".local" / "bin" / "tectonic"
    if local.exists():
        return str(local)
    raise SystemExit("Tectonic is unavailable.")


def build_figures() -> None:
    for script in FIGURE_SCRIPTS:
        subprocess.run([sys.executable, str(script)], check=True)


def build_docx() -> None:
    if not TEMPLATE_DOCX.exists():
        raise SystemExit(f"Moodle template not found: {TEMPLATE_DOCX}")
    command = [
        pandoc_binary(),
        "--from=markdown+tex_math_dollars+tex_math_single_backslash+raw_tex+autolink_bare_uris",
        "--to=docx",
        "--standalone",
        "--toc",
        "--toc-depth=3",
        f"--reference-doc={TEMPLATE_DOCX}",
        f"--resource-path={OUT_DIR}:{ROOT / 'paper' / 'figures'}",
        f"--output={OUT_DOCX}",
    ]
    text = thesis_word_layout.en_dashes(OUT_MD.read_text(encoding="utf-8"))
    subprocess.run(command, cwd=OUT_DIR, check=True, input=text.encode("utf-8"))
    strip_docx_comments(OUT_DOCX)
    # The list of figures uses the short titles that the PDF prints.
    short_titles = [re.sub(r"\s+", " ", title).replace("--", "\u2013") for title in re.findall(r"\\caption\[([^\]]*)\]", OUT_TEX.read_text(encoding="utf-8"))]
    thesis_word_layout.finish(OUT_DOCX, short_titles)


def keep_xml_prefixes(payload: bytes) -> None:
    """Re-use the part's own namespace prefixes (w:, r:, ...) when it is written back.

    Word accepts any prefix, but pandoc and other OOXML readers expect the standard ones.
    """
    import io

    for _, (prefix, uri) in ET.iterparse(io.BytesIO(payload), events=("start-ns",)):
        if prefix:
            ET.register_namespace(prefix, uri)


def strip_docx_comments(path: Path) -> None:
    """Remove comments and comment metadata inherited from the reference DOCX."""
    temp_path = path.with_suffix(".clean.docx")
    with zipfile.ZipFile(path, "r") as source:
        entries = {
            info.filename: (info, source.read(info.filename))
            for info in source.infolist()
        }

    content_types = "[Content_Types].xml"
    if content_types in entries:
        info, payload = entries[content_types]
        root = ET.fromstring(payload)
        for node in list(root):
            part_name = node.attrib.get("PartName", "")
            if part_name.startswith("/word/comments") or part_name == "/word/people.xml":
                root.remove(node)
        entries[content_types] = (
            info,
            ET.tostring(root, encoding="utf-8", xml_declaration=True),
        )

    relationships = "word/_rels/document.xml.rels"
    if relationships in entries:
        info, payload = entries[relationships]
        root = ET.fromstring(payload)
        for node in list(root):
            relation_type = node.attrib.get("Type", "")
            target = node.attrib.get("Target", "")
            if (
                relation_type.endswith("/comments")
                or "comments" in target
                or target == "people.xml"
            ):
                root.remove(node)
        entries[relationships] = (
            info,
            ET.tostring(root, encoding="utf-8", xml_declaration=True),
        )

    comment_tags = {
        "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}commentRangeStart",
        "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}commentRangeEnd",
        "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}commentReference",
    }
    document = "word/document.xml"
    if document in entries:
        info, payload = entries[document]
        keep_xml_prefixes(payload)
        root = ET.fromstring(payload)
        for parent in root.iter():
            for node in list(parent):
                if node.tag in comment_tags:
                    parent.remove(node)
        entries[document] = (
            info,
            ET.tostring(root, encoding="utf-8", xml_declaration=True),
        )

    with zipfile.ZipFile(temp_path, "w") as target:
        for name, (info, payload) in entries.items():
            if (
                name.startswith("word/comments")
                or name.startswith("word/_rels/comments")
                or name == "word/people.xml"
            ):
                continue
            target.writestr(info, payload)
    temp_path.replace(path)


def build_pdf() -> None:
    command = [
        tectonic_binary(),
        "-p",
        "--keep-logs",
        "--keep-intermediates",
        OUT_TEX.name,
    ]
    subprocess.run(command, cwd=OUT_DIR, check=True)
    if not OUT_PDF.exists():
        raise SystemExit(f"Assignment PDF was not produced: {OUT_PDF}")
    for suffix in (".aux", ".lof", ".log", ".lot", ".out", ".toc", ".xdv"):
        intermediate = OUT_DIR / f"{OUT_TEX.stem}{suffix}"
        intermediate.unlink(missing_ok=True)


def stamp_date(text: str, fmt: str) -> str:
    """Put THESIS_DATE on the title page; the source keeps whatever date it last had."""
    if fmt == "md":
        text, count = re.subn(r'(?m)^date: ".*"$', f'date: "{THESIS_DATE}"', text, count=1)
    else:
        text, count = re.subn(
            r"\{\\large \d{1,2} [A-Z][a-z]+ \d{4}\\par\}",
            lambda _: f"{{\\large {THESIS_DATE}\\par}}",
            text,
            count=1,
        )
    if count != 1:
        raise ValueError(f"Title-page date line not found in the {fmt} source")
    return text


def check_related_work(text: str, fmt: str) -> None:
    """The template requires a Discussion subsection that relates findings to prior research."""
    heading_pattern = (
        rf"(?m)^## [\d.]+ {RELATED_WORK_TITLE}\s*$" if fmt == "md"
        else rf"\\subsection\{{{RELATED_WORK_TITLE}\}}"
    )
    match = re.search(heading_pattern, text)
    if not match:
        raise ValueError(f"Section '{RELATED_WORK_TITLE}' is missing from the {fmt} source")
    next_heading = re.search(r"(?m)^## " if fmt == "md" else r"\\subsection\{", text[match.end():])
    body = text[match.end(): match.end() + next_heading.start()] if next_heading else text[match.end():]
    if len(re.findall(r"[A-Za-z]{2,}", body)) < MIN_RELATED_WORK_WORDS:
        raise ValueError(f"Section '{RELATED_WORK_TITLE}' is too short in the {fmt} source")


def prepare(source: Path, fmt: str) -> str:
    label = "Markdown" if fmt == "md" else "LaTeX"
    text = stamp_date(source.read_text(encoding="utf-8"), fmt)
    check_no_entry_material(text, fmt)
    check_related_work(text, fmt)
    validate_visible_language(f"thesis {label}", text)
    validate_examiner_numbers(f"thesis {label}", text)
    validate_review_numbers(f"thesis {label}", text)
    return text


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text(prepare(SOURCE_MD, "md"), encoding="utf-8")
    OUT_TEX.write_text(prepare(SOURCE_TEX, "tex"), encoding="utf-8")

    build_figures()
    build_docx()
    build_pdf()

    print(f"Assignment Markdown: {OUT_MD}")
    print(f"Assignment LaTeX: {OUT_TEX}")
    print(f"Assignment DOCX: {OUT_DOCX}")
    print(f"Assignment PDF: {OUT_PDF}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
