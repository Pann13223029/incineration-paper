#!/usr/bin/env python3
"""Check a writing revision of the graduation thesis.

The thesis text lives in two files that must say the same thing:
`paper/manuscript/professor/paper.md` (Word route) and `paper.tex` (PDF route).
A language revision must not change a number or drop a source. This script
reports, section by section:

1. Parity: prose paragraphs that differ between the Markdown and LaTeX files.
2. Numbers: numbers present in a base git revision but not now, and the reverse.
3. Citations: sources cited in the base revision but not now, and the reverse,
   plus any reference-list entry that is no longer cited anywhere.
4. Style: word count, sentences over 35 words, British spellings, and counts of
   the terms and hedges the style sheet in
   `paper/notes/planning/language-revision-plan.md` asks to reduce.

Usage:
    .venv/bin/python code/publishing/26_check_thesis_text.py --base HEAD
    .venv/bin/python code/publishing/26_check_thesis_text.py --base HEAD --section 1 --strict

With --strict the exit code is 1 when a listed section has a parity difference
or when any reference is left uncited.
"""

from __future__ import annotations

import argparse
import difflib
import importlib.util
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MD = ROOT / "paper" / "manuscript" / "professor" / "paper.md"
TEX = ROOT / "paper" / "manuscript" / "professor" / "paper.tex"
SECTION_NAMES = ["Abstract", "1", "2", "3", "4", "5", "6"]

BRITISH = (
    r"\b(?:utilis\w+|decarbonis\w+|formalis\w+|analys(?:e|ed|es|ing)\b|ageing|programme\w*|"
    r"modell\w+|labell\w+|behaviour\w*|favour\w*|colour\w*|centre\w*|organis\w+|"
    r"recognis\w+|emphasis(?:e|ed|es|ing)\b|characteris\w+|summaris\w+|minimis\w+|maximis\w+)"
)
WATCH_TERMS = [
    "plant", "sizing", "prevalence", "participation", "waste loading", "facility-year",
    "vintage", "estimand", "accounting", "not", "rather than", "therefore",
]
NUMBER = re.compile(r"(?<![\w.,])\d[\d,]*(?:\.\d+)?(?![\w]|\.\d)")


def _validator():
    spec = importlib.util.spec_from_file_location(
        "validate_repo_layout", ROOT / "code" / "publishing" / "24_validate_repo_layout.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def git_show(rev: str, path: Path) -> str:
    result = subprocess.run(
        ["git", "show", f"{rev}:{path.relative_to(ROOT)}"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    )
    return result.stdout


# --- splitting into sections ------------------------------------------------

def split_md(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    parts = re.split(r"(?m)^# (.+)$", text)
    for title, body in zip(parts[1::2], parts[2::2]):
        match = re.match(r"(\d)\. ", title)
        key = match.group(1) if match else title.strip()
        sections[key] = body
    return sections


def split_tex(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.S)
    if abstract:
        sections["Abstract"] = abstract.group(1)
    else:
        heading = re.search(r"\\section\*\{Abstract\}(.*?)(?=\\(?:section|tableofcontents|clearpage))", text, re.S)
        if heading:
            sections["Abstract"] = heading.group(1)
    parts = re.split(r"\\section\{([^}]*)\}", text)
    number = 0
    for title, body in zip(parts[1::2], parts[2::2]):
        number += 1
        body = re.split(r"\\section\*\{|\\appendix|\\end\{document\}", body)[0]
        sections[str(number)] = body
        if number == 6:
            break
    return sections


# --- prose extraction and normalization -------------------------------------

def prose_md(section: str) -> list[str]:
    section = re.sub(r"\\\[.*?\\\]", "", section, flags=re.S)
    paragraphs = []
    for block in re.split(r"\n\s*\n", section):
        block = block.strip()
        if not block or block.startswith(("|", "![", "#", "**Table", "**Figure", "**Keywords")):
            continue
        block = re.sub(r"(?m)^> ?", "", block)
        if re.match(r"(?:-|1\.) ", block):
            block = re.sub(r"(?m)^(?:-|\d+\.) +", "", block)  # list markers
        paragraphs.append(normalize(block, "md"))
    return [p for p in paragraphs if len(p.split()) > 3]


def prose_tex(section: str) -> list[str]:
    section = re.sub(r"(?m)(?<!\\)%.*$", "", section)
    # A table note sits inside its table in LaTeX and below it in Markdown.
    section = re.sub(
        r"\\begin\{table\}.*?\\end\{table\}",
        lambda m: "\n\n".join(re.findall(r"\\begin\{tabnote\}(.*?)\\end\{tabnote\}", m.group(0), re.S)),
        section, flags=re.S,
    )
    for env in ("figure", "table", "longtable", "equation", "align", "tabularx", "tabular", "center"):
        section = re.sub(rf"\\begin\{{{env}\*?\}}.*?\\end\{{{env}\*?\}}", "", section, flags=re.S)
    section = re.sub(r"\\begingroup.*?\\endgroup", "", section, flags=re.S)
    section = re.sub(r"\\(?:sub)*section\*?\{[^}]*\}", "", section)
    section = re.sub(r"\\(?:begin|end)\{(?:quote|itemize|enumerate)\}|\\item\b", "", section)
    section = re.sub(r"\\\[.*?\\\]", "", section, flags=re.S)
    section = re.sub(r"\\(?:clearpage|newpage|noindent|par|medskip|smallskip|bigskip)\b", "", section)
    section = re.sub(r"\\label\{[^}]*\}", "", section)
    paragraphs = [normalize(block.strip(), "tex") for block in re.split(r"\n\s*\n", section) if block.strip()]
    paragraphs = [re.sub(r"^and (?=$)", "", p) for p in paragraphs]
    return [p for p in paragraphs if len(p.split()) > 3]


def normalize(text: str, fmt: str) -> str:
    if fmt == "tex":
        text = re.sub(r"\\(?:textbf|textit|emph|mbox|text)\{([^{}]*)\}", r"\1", text)
        text = re.sub(r"\\(?:textbf|textit|emph)\{([^{}]*)\}", r"\1", text)
        text = re.sub(r"(Appendix Table|Table|Figure|Tables|Figures)~\\ref\{[^}]*\}", r"\1 #", text)
        text = re.sub(r"\\url\{([^}]*)\}", r"\1", text)
        text = re.sub(r'\\"\{([a-zA-Z])\}', lambda m: {"u": "ü", "o": "ö", "a": "ä"}.get(m.group(1), m.group(1)), text)
        text = text.replace(r"$^{\circ}$C", "°C").replace(r"^{\circ}C", "°C")
        text = text.replace("``", '"').replace("''", '"')
        text = text.replace("---", "-").replace("--", "-")
        text = text.replace(r"\(", "$").replace(r"\)", "$")
        text = re.sub(r"\\([%&$_#])", r"\1", text)
        text = text.replace(r"$\times$", "×").replace("~", " ").replace(r"\,", "").replace(r"\ ", " ")
    else:
        text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
        text = re.sub(r"(?<![\w*])\*([^*]{1,80})\*(?![\w*])", r"\1", text)
        text = re.sub(r"(Appendix Table|Table|Figure) [A-C]?\.?\d+", r"\1 #", text)
        text = text.replace("“", '"').replace("”", '"').replace("’", "'").replace("–", "-").replace("—", "-")
    text = text.replace("$", "")
    return re.sub(r"\s+", " ", text).strip()


def sentences(paragraphs: list[str]) -> list[str]:
    out = []
    for paragraph in paragraphs:
        protected = re.sub(r"\b(et al|e\.g|i\.e|vs|Fig|approx)\.", r"\1<dot>", paragraph)
        out.extend(s.replace("<dot>", ".") for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", protected))
    return [s for s in out if len(s.split()) > 2]


# --- reports ----------------------------------------------------------------

def parity(md_sections: dict[str, str], tex_sections: dict[str, str], keys: list[str]) -> dict[str, list[str]]:
    report: dict[str, list[str]] = {}
    for key in keys:
        md_paragraphs = prose_md(md_sections.get(key, ""))
        tex_paragraphs = prose_tex(tex_sections.get(key, ""))
        problems = []
        tex_left = list(tex_paragraphs)
        for paragraph in md_paragraphs:
            if paragraph in tex_left:
                tex_left.remove(paragraph)
                continue
            close = difflib.get_close_matches(paragraph, tex_left, n=1, cutoff=0.6)
            if close:
                tex_left.remove(close[0])
                a, b = paragraph.split(), close[0].split()
                matcher = difflib.SequenceMatcher(None, a, b)
                diffs = [
                    f"md[{' '.join(a[i1:i2])}] tex[{' '.join(b[j1:j2])}]"
                    for tag, i1, i2, j1, j2 in matcher.get_opcodes() if tag != "equal"
                ]
                problems.append(f"differs: {paragraph[:50]}... :: " + "; ".join(diffs[:4]))
            else:
                problems.append(f"only in md: {paragraph[:90]}...")
        problems.extend(f"only in tex: {p[:90]}..." for p in tex_left)
        report[key] = problems
    return report


def numbers(section: str) -> Counter:
    flat = re.sub(r"!\[[^\]]*\]\([^)]*\)", lambda m: m.group(0).split("](")[0], section)
    return Counter(NUMBER.findall(flat))


def reference_keys(md_text: str) -> list[tuple[str, str]]:
    body = md_text.split("\n# References", 1)[1].split("\n# ", 1)[0]
    keys = []
    for entry in re.split(r"\n\s*\n", body):
        entry = re.sub(r"\s+", " ", entry).strip()
        match = re.match(r"(.+?)\s\((\d{4}|n\.d\.)[a-z]?\)", entry)
        if not match:
            continue
        authors = match.group(1)
        first = authors.split(",")[0].strip().rstrip(".")
        if re.match(r"^[A-Z][\w'’\-]+$", first) and "," in authors:
            name = first
        else:
            name = authors.rstrip(".")
        keys.append((name, match.group(2)))
    return keys


def cited(section: str, keys: list[tuple[str, str]]) -> set[str]:
    flat = re.sub(r"\s+", " ", section)
    found = set()
    for name, year in keys:
        pattern = re.escape(name) + r"(?! Japan Environmental)[^()]{0,45}?\(?[^()]{0,30}?" + re.escape(year)
        direct = re.escape(name) + r"(?: et al\.| (?:&|and) [A-Z][\w\-]+)?,? \(?(?:(?:19|20)\d{2}[a-z]?, )*" + re.escape(year)
        if re.search(direct, flat) or re.search(pattern, flat) and re.search(direct, flat):
            found.add(f"{name} ({year})")
    return found


def style(md_section: str, validator) -> dict[str, object]:
    paragraphs = prose_md(md_section)
    sents = sentences(paragraphs)
    lengths = [len(s.split()) for s in sents]
    prose = " ".join(paragraphs)
    return {
        "words": validator.count_words(validator.reader_main_text(md_section)),
        "mean_sentence": round(sum(lengths) / len(lengths), 1) if lengths else 0,
        "long": [s for s in sents if len(s.split()) > 35],
        "british": sorted(set(m.group(0).lower() for m in re.finditer(BRITISH, prose, re.I))),
        "terms": {t: len(re.findall(rf"\b{re.escape(t)}\w*", prose, re.I)) for t in WATCH_TERMS},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--base", default="HEAD", help="git revision to compare numbers and citations with")
    parser.add_argument("--section", action="append", help="section to report (Abstract, 1-6); repeatable")
    parser.add_argument("--strict", action="store_true", help="fail on parity differences in the listed sections")
    parser.add_argument("--show-long", action="store_true", help="print every sentence over 35 words")
    args = parser.parse_args()
    keys = args.section or SECTION_NAMES

    validator = _validator()
    md_text, tex_text = MD.read_text(encoding="utf-8"), TEX.read_text(encoding="utf-8")
    md_now, tex_now = split_md(md_text), split_tex(tex_text)
    base_text = git_show(args.base, MD)
    md_base = split_md(base_text)
    refs = reference_keys(md_text)
    failed = False

    parity_report = parity(md_now, tex_now, keys)
    total_words = 0
    for key in SECTION_NAMES:
        if key != "Abstract":
            total_words += validator.count_words(validator.reader_main_text(md_now.get(key, "")))

    for key in keys:
        now, base = md_now.get(key, ""), md_base.get(key, "")
        info = style(now, validator)
        base_words = validator.count_words(validator.reader_main_text(base))
        print(f"\n=== Section {key}: {info['words']} words (was {base_words}); "
              f"mean sentence {info['mean_sentence']} words; {len(info['long'])} over 35 ===")

        problems = parity_report[key]
        print(f"Parity md/tex: {'OK' if not problems else str(len(problems)) + ' difference(s)'}")
        for problem in problems:
            print(f"  - {problem}")
        if problems and args.strict:
            failed = True

        n_now, n_base = numbers(now), numbers(base)
        lost = sorted(set(n_base) - set(n_now))
        gained = sorted(set(n_now) - set(n_base))
        print(f"Numbers: {len(set(n_now))} distinct; lost {lost or 'none'}; new {gained or 'none'}")
        repeats = {n: (n_base[n], n_now[n]) for n in n_now if n_base[n] != n_now[n] and n in n_base}
        if repeats:
            print("  repeat counts changed (was, now): " + ", ".join(f"{n} {v}" for n, v in sorted(repeats.items())))

        c_now, c_base = cited(now, refs), cited(base, refs)
        print(f"Citations: {len(c_now)} sources; dropped {sorted(c_base - c_now) or 'none'}; "
              f"added {sorted(c_now - c_base) or 'none'}")

        if info["british"]:
            print(f"British spellings: {', '.join(info['british'])}")
        print("Watch terms: " + ", ".join(f"{t} {n}" for t, n in info["terms"].items() if n))
        if args.show_long:
            for sentence in info["long"]:
                print(f"  long ({len(sentence.split())}): {sentence}")

    main_text = "\n".join(md_now.get(k, "") for k in SECTION_NAMES)
    everywhere = cited(main_text + md_text.split("\n# References", 1)[1].split("\n# ", 1)[1]
                       if "\n# " in md_text.split("\n# References", 1)[1] else main_text, refs)
    uncited = sorted(f"{n} ({y})" for n, y in refs if f"{n} ({y})" not in everywhere)
    print(f"\nReference list: {len(refs)} entries; uncited in the thesis: {uncited or 'none'}")
    if uncited and args.strict:
        failed = True
    print(f"Main text (Introduction to Conclusion): {total_words} words; APU minimum 6500")
    if total_words < 6500:
        failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
