#!/usr/bin/env python3
"""Build the Moodle-template graduation-thesis assignment profile.

The professor-facing thesis remains the technical source of truth. This build
creates a separate reader-facing profile with template-compatible typography,
fewer equations in the main narrative, and technical formulas retained in an
appendix.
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

# Title-page date: the build date unless THESIS_DATE is set, e.g. "15 January 2027".
THESIS_DATE = os.environ.get("THESIS_DATE") or f"{date.today().day} {date.today():%B %Y}"

# Only the figures the two-question thesis shows; the entry figures (sample flow,
# entry support, post-entry pathways) belong to the cut RQ2 and are not rebuilt here.
FIGURE_SCRIPTS = [
    ROOT / "paper" / "figures" / "build_figure1_two_part_framework.py",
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


def replace_span(
    text: str,
    start: str,
    end: str,
    replacement: str,
    *,
    keep_end: bool = True,
) -> str:
    start_index = text.find(start)
    if start_index < 0:
        raise ValueError(f"Assignment transform start marker not found: {start}")
    end_index = text.find(end, start_index)
    if end_index < 0:
        raise ValueError(f"Assignment transform end marker not found: {end}")
    suffix_index = end_index if keep_end else end_index + len(end)
    return text[:start_index] + replacement + text[suffix_index:]


def replace_literal(text: str, old: str, new: str) -> str:
    if old not in text:
        raise ValueError(f"Assignment transform text not found: {old[:80]}")
    return text.replace(old, new)


RQ1_MD = """The first research question compares four transparent percentages rather
than asking readers to follow several similar formulas. Facility participation
is the percentage of retained records reporting positive installed electrical
capacity. The active-facility version uses only records with positive annual
throughput in the denominator. Throughput coverage is the share of recorded
waste processed at facilities reporting positive electricity output. Design-
capacity coverage is the share of national waste-processing capacity located at
facilities reporting positive installed electrical capacity.

These measures answer different questions. Facility participation shows how
widely generation equipment appears across records, whereas throughput and
design-capacity coverage show how much waste activity or nominal processing
capacity lies within the generating segment. Positive output is used for the
throughput numerator because installed equipment does not guarantee generation
in every year.

The annual percentages are repeated cross-sections, not direct conversion rates
for continuing facilities. The analysis therefore repeats the FY2005 and FY2024
comparison among administrative lineages observed in both endpoint years, then
applies stricter same-episode and complete-panel checks. Endpoint-only groups
describe changes in observed fleet composition, but administrative appearance
or disappearance is not treated as verified physical opening or closure. An
exact decomposition (Melitz & Polanec, 2015) splits the all-record change into
continuing, appearing, and disappearing records. The
formal definitions and accounting expressions are consolidated in Appendix A.

"""

RQ1_TEX = r"""The first research question compares four transparent percentages rather
than asking readers to follow several similar formulas. Facility participation
is the percentage of retained records reporting positive installed electrical
capacity. The active-facility version uses only records with positive annual
throughput in the denominator. Throughput coverage is the share of recorded
waste processed at facilities reporting positive electricity output. Design-
capacity coverage is the share of national waste-processing capacity located at
facilities reporting positive installed electrical capacity.

These measures answer different questions. Facility participation shows how
widely generation equipment appears across records, whereas throughput and
design-capacity coverage show how much waste activity or nominal processing
capacity lies within the generating segment. Positive output is used for the
throughput numerator because installed equipment does not guarantee generation
in every year.

The annual percentages are repeated cross-sections, not direct conversion rates
for continuing facilities. The analysis therefore repeats the FY2005 and FY2024
comparison among administrative lineages observed in both endpoint years, then
applies stricter same-episode and complete-panel checks. Endpoint-only groups
describe changes in observed fleet composition, but administrative appearance
or disappearance is not treated as verified physical opening or closure. An
exact decomposition (Melitz \& Polanec, 2015) splits the all-record change into
continuing, appearing, and disappearing records. The
formal definitions and accounting expressions are consolidated in Appendix A.

"""

TECHNICAL_MD = r"""### A.1 Coverage and component formulas

This appendix gives the formal definitions behind the coverage and component analyses.

For installed-capacity and positive-output participation:

\[
P_t^{K,all}=\frac{\sum_i I_{it}^{K}}{N_t},\qquad
P_t^{K,active}=\frac{\sum_i I_{it}^{K}I_{it}^{W}}{\sum_i I_{it}^{W}},
\]

\[
P_t^{G,all}=\frac{\sum_i I_{it}^{G}}{N_t},\qquad
P_t^{G,active}=\frac{\sum_i I_{it}^{G}}{\sum_i I_{it}^{W}}.
\]

For throughput and design-capacity coverage:

\[
P_t^{throughput}=\frac{\sum_i W_{it}I_{it}^{G}}{\sum_i W_{it}},\qquad
P_t^{design}=\frac{\sum_i C_{it}I_{it}^{K}}{\sum_i C_{it}}.
\]

The valid-generator fleet identity is

\[
\frac{\sum_i G_{it}^{valid}}{\sum_i W_{it}}
=\left(\frac{\sum_i W_{it}^{valid}}{\sum_i W_{it}}\right)
\left(\frac{\sum_i G_{it}^{valid}}{\sum_i W_{it}^{valid}}\right).
\]

The installed-capacity and capacity-factor models are

\[
\log K_{it}=\alpha_K+\mathbf{V}_{it}\boldsymbol{\beta}_K
+\beta_{KC}\log C_{it}+\mathbf{T}_{it}\boldsymbol{\eta}_K
+\lambda_t+\varepsilon_{Kit},
\]

\[
\log F_{it}=\alpha_F+\mathbf{V}_{it}\boldsymbol{\beta}_F
+\beta_{FC}\log C_{it}+\beta_U U_{it}
+\mathbf{T}_{it}\boldsymbol{\eta}_F+\lambda_t+\varepsilon_{Fit}.
\]

With a common design matrix, the component regressions satisfy

\[
\log D_{it}=\mathbf{X}_{it}\boldsymbol\gamma_D+e_{Dit},\quad
\log F_{it}=\mathbf{X}_{it}\boldsymbol\gamma_F+e_{Fit},
\]

\[
\log U_{it}=\mathbf{X}_{it}\boldsymbol\gamma_U+e_{Uit},\quad
\log Y_{it}=\mathbf{X}_{it}\boldsymbol\gamma_Y+e_{Yit},
\]

and therefore \(\gamma_Y=\gamma_D+\gamma_F-\gamma_U\) for each cohort
contrast. This is an accounting identity, not a causal mediation result.

"""

TECHNICAL_TEX = r"""\subsection{Coverage and component formulas}

This appendix gives the formal definitions behind the coverage and component analyses.

For installed-capacity and positive-output participation,
\begin{align*}
P_t^{K,\mathrm{all}}&=\frac{\sum_i I_{it}^{K}}{N_t}, &
P_t^{K,\mathrm{active}}&=\frac{\sum_i I_{it}^{K}I_{it}^{W}}{\sum_i I_{it}^{W}},\\
P_t^{G,\mathrm{all}}&=\frac{\sum_i I_{it}^{G}}{N_t}, &
P_t^{G,\mathrm{active}}&=\frac{\sum_i I_{it}^{G}}{\sum_i I_{it}^{W}}.
\end{align*}
Throughput and design-capacity coverage are
\[
P_t^{\mathrm{throughput}}=\frac{\sum_i W_{it}I_{it}^{G}}{\sum_i W_{it}},
\qquad
P_t^{\mathrm{design}}=\frac{\sum_i C_{it}I_{it}^{K}}{\sum_i C_{it}}.
\]
The valid-generator fleet identity is
\[
\frac{\sum_i G_{it}^{\mathrm{valid}}}{\sum_i W_{it}}
=\left(\frac{\sum_i W_{it}^{\mathrm{valid}}}{\sum_i W_{it}}\right)
\left(\frac{\sum_i G_{it}^{\mathrm{valid}}}{\sum_i W_{it}^{\mathrm{valid}}}\right).
\]
The installed-capacity and capacity-factor models are
\begin{align*}
\log K_{it}&=\alpha_K+V_{it}'\beta_K+\beta_{KC}\log C_{it}
+T_{it}'\eta_K+\lambda_t+\varepsilon_{Kit},\\
\log F_{it}&=\alpha_F+V_{it}'\beta_F+\beta_{FC}\log C_{it}
+\beta_U U_{it}+T_{it}'\eta_F+\lambda_t+\varepsilon_{Fit}.
\end{align*}
With a common design matrix, the component regressions satisfy
\begin{align*}
\log D_{it}&=X_{it}'\gamma_D+e_{Dit}, &
\log F_{it}&=X_{it}'\gamma_F+e_{Fit},\\
\log U_{it}&=X_{it}'\gamma_U+e_{Uit}, &
\log Y_{it}&=X_{it}'\gamma_Y+e_{Yit},
\end{align*}
and therefore $\gamma_Y=\gamma_D+\gamma_F-\gamma_U$ for each cohort
contrast. This is an accounting identity, not a causal mediation result.

"""


ABSTRACT_MD = """Facility counts can misdiagnose electricity recovery when they collapse fleet
coverage and engineering performance into one statistic. This thesis
deterministically links 23,593 Japanese municipal-incinerator records from
fiscal year (FY) 2005 to FY2024 into 1,690 stable administrative lineages. In
FY2024, 41.1% of records reported installed electrical capacity, yet
positive-output facilities handled 80.1% of recorded waste throughput and
installed-capacity facilities represented 70.5% of processing design capacity.
The all-record installed-capacity share rose by 19.5 percentage points from
FY2005 but by only 2.2 points among 732 lineages observed at both endpoints; an
exact decomposition attributes the rest to appearing and disappearing records.
Among 6,511 engineering-valid generator-years, adjusted installed capacity was
79.1%, 58.6%, and 23.5% lower in pre-1990, 1990s, and 2000s start-year cohorts
than in the 2010-or-later cohort, while annual capacity-factor proxies were not
uniformly lower; these cohort gaps combine design vintage, ageing, and survival.
Installed sizing was the largest accounting component of each older cohort's
gap in gross generation per tonne. The contribution is a two-margin national
diagnosis of coverage and generator sizing; it does not identify physical
projects or causal effects.
"""

ABSTRACT_TEX = ABSTRACT_MD.replace("%", r"\%")

STRUCTURE_MD = """The remainder of the thesis is organized as follows. Section 2 reviews
research on waste-to-energy within the waste hierarchy, Japan's municipal
context, the measurement of energy-recovery performance, and infrastructure
persistence, and identifies the research gap. Section 3 describes the data, the
reconstruction of facility lineages, and the methods used for each research
question. Section 4 reports the results for RQ1 and RQ2 in turn. Section 5
interprets the findings and discusses their implications and limitations.
Section 6 concludes. Appendix A gives the formal model definitions and coefficient tables, and
Appendix B documents the lineage algorithm, engineering bounds, and additional
component diagnostics.

"""

STRUCTURE_TEX = STRUCTURE_MD

DATA_AVAILABILITY_MD = """The facility-level source data are derived from the Ministry of the Environment
Japan General Waste Treatment Survey, which is publicly released by the
Ministry and e-Stat. e-Stat permits reuse and modification with source citation
under terms compatible with Creative Commons Attribution 4.0. The thesis itself
contains the data definitions, sample construction, model equations, principal
estimates, robustness summaries, and interpretive limitations needed to assess
its argument. Analysis code and derived tables are available from the author on
request.

"""

DATA_AVAILABILITY_TEX = DATA_AVAILABILITY_MD

# Word-count reduction for the Moodle profile. The professor profile keeps the
# full text; these cuts move technical detail to Appendix B, replace prose that
# repeats a table, and state each standard caveat once.

SIGNIFICANCE_MD = """The significance is threefold. Academically, the thesis shows how coverage and generator performance can be studied together without collapsing
their different denominators and comparison populations, and why identity
reconstruction is part of the research design. Practically, it tells national
and municipal decision-makers whether low participation by count also means low
coverage of waste activity and whether a gross-output difference reflects
generator size or annual use. Socially, it keeps electricity recovery within the
waste hierarchy. Section 5.3 returns to each implication after the results.

"""

LINEAGE_SUMMARY_MD = """The resolver therefore constructs a *stable administrative lineage*: a sequence
of records judged to describe the same continuing administrative facility or
site history, not a claim that ownership, buildings, or equipment remain
unchanged. The deterministic algorithm normalizes names and identifiers,
collapses exact duplicates, compares records only within prefecture using name,
municipality, start year, capacity, furnace count, facility type, and official
code, resolves adjacent years before short gaps, and assigns links one-to-one.
Large reported configuration changes within a lineage start a new asset
episode. The result contains 1,690 stable administrative lineages and 1,767
asset episodes. Sixteen accepted links, spanning 14 lineages, have a low
matching margin but strong evidence; the component analyses
therefore include identity-certain sensitivities that exclude all 14 lineages.
Appendix B gives the full algorithm, match-audit counts, executable tests, and
the blinded clerical-review packet, whose independent completion remains
outstanding.

"""

COMPONENT_DIAGNOSTICS_MD = """Appendix B reports a specification diagnostic, rank persistence, and
robustness checks across periods, weights, bounds, and identity-uncertain
lineages; the component conclusions are stable across them. Generator design
intensity is the most persistent component, with adjacent-year rank persistence
of 0.995 and a within-to-total variance ratio of 0.016, compared with 0.873 and
0.426 for capacity factor. Sizing is therefore mostly a between-asset design
attribute, while annual capacity factor varies much more within assets.

"""

RQ1_CLOSING_MD = """The result does not imply that the remaining 19.9% of operating throughput can
or should all be equipped, and it does not measure internal electricity use, net
export, heat recovery, or project cost. Matching the facility denominator to
observed activity narrows the count-volume contrast but does not remove it.

"""

IMPLICATIONS_MD = """**Academic implications.** Existing studies analyse system outcomes, facility
performance, and Japanese waste-to-energy policy, but those questions do not
share one denominator or comparison population. Treating them as if they did can
turn a descriptive fleet share into a performance statement, or a conditional
generator comparison into an explanation of why some facilities lack generators. The thesis shows that the two questions can be studied together without collapsing their estimands, and
that identity reconstruction is part of the research design: endpoint comparisons depend on which annual records are considered continuous.

**Implications for practice.** Monitoring should report facility, throughput,
and design-capacity coverage together. The Ministry's headline count, 41.9% of
incinerators generating electricity, could be published alongside throughput
coverage: in FY2024 the 469 operating non-generators processed 6.14 million
tonnes, 19.9% of recorded waste, which is the volume any further expansion of
generation would address. Prefectural consolidation plans, which target
continuous plants of 300 t/day or more, could be monitored with the same three
measures. 
Generator-years should be compared conditional on sizing and start-year cohort
before gross MWh/t is read as an operating gap. These are diagnostic
implications, not a ranked list of projects: whether a municipality should
build, replace, coordinate, maintain, or retire a facility also depends on
capital costs, waste-supply agreements, grid and internal-use conditions, heat
demand, and emissions controls.

**Social implications.** Recovering electricity can reduce wasted combustion
heat, but it does not make waste prevention, reuse, and recycling unnecessary.
Clear measurement prevents a high throughput-coverage statistic from being
presented as proof of environmental optimality, and avoids treating every
non-generating facility as an equally feasible opportunity when local waste
supply, costs, grid access, and alternative treatment arrangements remain
unobserved.

"""

CONCLUSION_MD = """Japan's municipal-incineration fleet looks different at two margins. At the
coverage margin, installed capacity appears in 41.1% of FY2024 records, yet
positive-output facilities handle 80.1% of throughput and installed-capacity
facilities hold 70.5% of processing design capacity; the 19.50-point all-record
rise since FY2005 is only 2.19 points among endpoint-common lineages, consistent
with a substantial fleet-composition contribution. At the component margin,
older start-year cohorts have much smaller installed generators but not
uniformly lower annual capacity factors, so sizing is the largest accounting
component of their gross-intensity gaps.

The contribution is a two-margin diagnostic: reconstruct lineages before
comparing facilities over time, separate counts from covered activity, and
separate installed design from annual use. None of these associations is
causal. Future research should verify appearing and disappearing records with
commissioning and closure records, examine first generator installation at
existing facilities once such records are available, add net-export,
useful-heat, cost, and waste-composition data to characterize performance, and,
once policy exposure is observed, evaluate the effects of feed-in tariffs,
subsidies, and facility consolidation.

"""

RELATED_WORK_TITLE = "Relation to prior research"
MIN_RELATED_WORK_WORDS = 100

RELATED_WORK_BRIEF = "paper/notes/planning/section-5-2-source-brief.md"

RELATED_WORK_PLACEHOLDER_MD = """**[Placeholder: the author is writing this section. See
{BRIEF}.]**

"""

# Sentences whose caveat is already stated in the Methods definitions or in
# Section 5.4. Either format may lack a sentence; the build reports how many
# matched.
REPEATED_CAVEATS = [
    "The study does not estimate the effect of a specific equipment project, "
    "infer a physical closure from administrative absence, or calculate net "
    "electricity export, useful heat, lifecycle emissions, or recoverable "
    "technical potential.",
    "It also does not estimate life-cycle greenhouse-gas savings, avoided "
    "generation, pollutant exposure, ash management, heat use, or social welfare.",
    "Keeping these outcomes outside the estimand prevents the gross electricity "
    "measures reported below from becoming an unsupported claim of overall "
    "sustainability.",
    "These coefficients describe annual use of installed kW.",
    "They do not show that utilization has an independent positive association "
    "with gross MWh/t after generator sizing is represented.",
    "These exact conditional sums are accounting attribution, not causal mediation.",
    "The exact component sum is reconciliation by construction, not independent "
    "evidence.",
]


def _flex(phrase: str) -> str:
    """Regex for a phrase that tolerates line wrapping and LaTeX-escaped %."""
    return r"\s+".join(
        re.escape(token).replace("%", r"\\?%") for token in phrase.split()
    )


def _find(text: str, phrase: str, pos: int = 0) -> re.Match[str]:
    match = re.compile(_flex(phrase)).search(text, pos)
    if match is None:
        raise ValueError(f"Assignment cut marker not found: {phrase[:80]}")
    return match


def _line_start(text: str, index: int) -> int:
    return text.rfind("\n", 0, index) + 1


def cut_between(
    text: str,
    start: str,
    end: str,
    new: str,
    *,
    keep_end: bool = True,
    whole_lines: bool = False,
) -> str:
    """Replace from start up to end; whole_lines snaps markers to line starts,
    so a Markdown heading is matched by its title regardless of its number."""
    start_match = _find(text, start)
    end_match = _find(text, end, start_match.end())
    begin = start_match.start()
    stop = end_match.start() if keep_end else end_match.end()
    if whole_lines:
        begin = _line_start(text, begin)
        if keep_end:
            stop = _line_start(text, stop)
    return text[:begin] + new + text[stop:]


def insert_before(text: str, marker: str, new: str) -> str:
    index = _line_start(text, _find(text, marker).start())
    return text[:index] + new + text[index:]


def take_between(text: str, start: str, end: str) -> tuple[str, str]:
    start_match = _find(text, start)
    end_match = _find(text, end, start_match.end())
    taken = text[start_match.start() : end_match.start()]
    return text[: start_match.start()] + text[end_match.start() :], taken


def drop_sentence(text: str, sentence: str) -> tuple[str, bool]:
    pattern = re.compile(_flex(sentence) + r"(?:[ \t]+|\n(?=\S))?")
    updated, count = pattern.subn("", text, count=1)
    return updated, bool(count)


def to_format(text: str, fmt: str) -> str:
    if fmt == "md":
        return text.replace("{BRIEF}", RELATED_WORK_BRIEF)
    text = text.replace("%", r"\%")
    text = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", text, flags=re.S)
    text = re.sub(r"(?<!\\)\*(.+?)\*", r"\\emph{\1}", text, flags=re.S)
    text = re.sub(r"(?<=\d)-(?=\d)", "--", text)
    # Paths are inserted after the en-dash conversion so "5-2" stays literal.
    return text.replace("{BRIEF}", rf"\url{{{RELATED_WORK_BRIEF}}}")


def heading(level: int, number: str, title: str, fmt: str) -> str:
    if fmt == "md":
        return f"{'#' * level} {number} {title}".replace("  ", " ") + "\n\n"
    command = {1: r"\section", 2: r"\subsection", 3: r"\subsubsection"}[level]
    return f"{command}{{{title}}}\n\n"


def renumber_discussion_md(text: str) -> str:
    start = text.index("# 5. Discussion")
    end = text.index("# 6. Conclusion")
    counter = iter(range(1, 100))
    section = re.sub(
        r"(?m)^## 5\.\d+ ",
        lambda _match: f"## 5.{next(counter)} ",
        text[start:end],
    )
    return text[:start] + section + text[end:]


def apply_word_cuts(text: str, fmt: str) -> str:
    md = fmt == "md"

    def pick(md_marker: str, tex_marker: str) -> str:
        return md_marker if md else tex_marker

    # Introduction: drop the RQ reader map (Table 2 lists each frame) and
    # shorten the significance paragraphs, which Section 5.3 now carries.
    text = cut_between(
        text,
        pick("**Reader map for the two research questions**",
             r"\noindent\begin{minipage}{\textwidth}"),
        pick("![Figure 1.", r"\begin{figure}[!htbp]"),
        "",
    )
    text = cut_between(
        text,
        "The academic significance lies primarily",
        "The remainder of the thesis is organized",
        to_format(SIGNIFICANCE_MD, fmt),
    )
    text = cut_between(
        text,
        pick("**What this design changes.**", r"\noindent\textbf{What this design changes.}"),
        pick("# 3. Methodology", r"\section{Methodology}"),
        "",
    )

    # Section 3.2: keep a summary; move the algorithm, audit counts, tests, and
    # clerical packet to Appendix B.
    text, lineage_detail = take_between(
        text,
        "The algorithm is deterministic and proceeds as follows.",
        pick("## 3.3 Analytical frames", r"\subsection{Analytical frames"),
    )
    text = cut_between(
        text,
        "The resolver therefore constructs",
        pick("## 3.3 Analytical frames", r"\subsection{Analytical frames"),
        to_format(LINEAGE_SUMMARY_MD, fmt),
    )

    # Section 3.5: move the bounds rationale and the component diagnostics to
    # Appendix B.
    component_models = pick(
        "### 3.5.2 Primary component models", r"\subsubsection{Primary component models}"
    )
    text, bounds_detail = take_between(
        text, "These thresholds are broad plausibility screens", component_models
    )
    text = insert_before(
        text,
        component_models,
        "Appendix B explains these plausibility bounds and their conservative and "
        "broad alternatives.\n\n",
    )
    text, diagnostic_methods = take_between(
        text, "A specification diagnostic compares", pick("# 4. Results", r"\section{Results}")
    )

    # Results: remove "Answer first" interpretation and prose that repeats
    # Table 4.
    answer_first = (
        r"\*\*Answer first\.\*\*.*?\n\n" if md else r"\\noindent\\textbf\{Answer first\.\}.*?\n\n"
    )
    text = re.sub(answer_first, "", text, flags=re.S)
    text = cut_between(
        text,
        "The official 415/991 ratio",
        pick("Annual repeated-cross-section installed-capacity", "Installed-capacity participation rises"),
        "",
    )
    text = cut_between(
        text,
        "The result does not imply that the remaining",
        pick("## 4.2 RQ2", r"\subsection{RQ2"),
        to_format(RQ1_CLOSING_MD, fmt),
    )
    text = cut_between(
        text,
        "The RQ2 conclusion rests first on separate",
        "Reported facility start-year cohorts differ much more",
        "",
    )
    discussion = pick("# 5. Discussion", r"\section{Discussion}")
    text, component_diagnostics = take_between(
        text, "An accounting-consistency diagnostic compares", discussion
    )
    text = insert_before(text, discussion, to_format(COMPONENT_DIAGNOSTICS_MD, fmt))

    # Discussion: merge the narrative table with the direct answers, leave a
    # slot for the author's Section 5.2, and state implications by audience.
    text = cut_between(
        text,
        pick("## 5.1 What the thesis changes", r"\subsection{What the thesis changes"),
        "Each analytical margin corrects",
        heading(2, "5.1", "Answers to the research questions", fmt),
    )
    # 5.1 now carries the direct answers, so their own heading goes.
    text = cut_between(
        text,
        pick("## 5.2 Direct answers to the research questions",
             r"\subsection{Direct answers to the research questions}"),
        "RQ1 is answered by matched state",
        "",
        whole_lines=True,
    )
    text = re.sub(r"\n{3,}", "\n\n", text)
    implications = pick("Evidence-bound implications", r"\subsection{Evidence-bound implications}")
    placeholder = to_format(RELATED_WORK_PLACEHOLDER_MD, fmt)
    if RELATED_WORK_TITLE not in text:
        text = insert_before(
            text, implications, heading(2, "5.2", RELATED_WORK_TITLE, fmt) + placeholder
        )
        print(f"WARNING ({fmt}): Section 5.2 '{RELATED_WORK_TITLE}' is a placeholder.")
    else:
        title = _find(text, RELATED_WORK_TITLE)
        body_start = text.index("\n", title.end()) + 1
        body = text[body_start : _find(text, implications, body_start).start()]
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        if len(re.findall(r"[A-Za-z]{2,}", body)) < MIN_RELATED_WORK_WORDS:
            text = text[:body_start] + "\n" + placeholder + text[body_start:]
            print(f"WARNING ({fmt}): Section 5.2 '{RELATED_WORK_TITLE}' is still empty.")
    text = cut_between(
        text,
        implications,
        pick("Limitations and next evidence needed", r"\subsection{Limitations"),
        heading(2, "5.3", "Implications for academia, practice, and society", fmt)
        + to_format(IMPLICATIONS_MD, fmt),
        whole_lines=True,
    )

    # Conclusion: three headline findings plus future research.
    text = cut_between(
        text,
        pick("# 6. Conclusion", r"\section{Conclusion}"),
        pick("# Acknowledgements", r"\section*{Acknowledgements}"),
        heading(1, "6.", "Conclusion", fmt) + to_format(CONCLUSION_MD, fmt),
    )

    # Repeated caveats.
    dropped = 0
    for sentence in REPEATED_CAVEATS:
        text, found = drop_sentence(text, sentence)
        dropped += found
    print(f"{fmt}: dropped {dropped}/{len(REPEATED_CAVEATS)} repeated caveat sentences")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Appendix B collects the moved technical detail.
    appendix = (
        heading(1, "Appendix B.", "Additional methods and diagnostics", fmt)
        + heading(2, "B.1", "Lineage reconstruction details", fmt)
        + "This appendix documents the lineage resolver summarized in Section 3.2. "
        + lineage_detail.strip()
        + "\n\n"
        + heading(2, "B.2", "Engineering plausibility bounds", fmt)
        + bounds_detail.strip()
        + "\n\n"
        + heading(2, "B.3", "Additional engineering diagnostics", fmt)
        + diagnostic_methods.strip()
        + "\n\n"
        + component_diagnostics.strip()
        + "\n\n"
    )
    if md:
        text = renumber_discussion_md(text)
        return text.rstrip() + "\n\n" + appendix
    return text.replace(r"\end{document}", appendix + r"\end{document}")


def clean_language(text: str) -> str:
    replacements = {
        "human validation gate": "outstanding validation step",
        "checked-in parser": "data-processing procedure",
        "revision-frozen": "primary",
        "Revision-frozen": "Primary",
        "internally frozen": "predefined",
        "memo comparison level": "comparison level",
        "memo-continuity and tail-sensitivity contrast":
            "predefined upper-tail sensitivity contrast",
        "legacy-style": "baseline",
        "professor discussion": "future investigation",
        "professor or later reviewer": "readers",
        "without consulting external files": "within this document",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(
        r"The primary 300-versus-100 contrast is retained for continuity with the\s+model\s+"
        r"decision record, but its empirical support is (?:made )?explicit\.",
        "The 300-versus-100 contrast is retained as an upper-tail sensitivity "
        "comparison, and its limited empirical support is made explicit.",
        text,
    )
    text = re.sub(
        r"The\s+professor-facing draft can be evaluated with that limitation visible\.",
        "This limitation remains explicit throughout the analysis.",
        text,
    )
    text = text.replace("The earlier 11-parameter", "The expanded 11-parameter")
    text = text.replace("the earlier 11-parameter", "the expanded 11-parameter")
    text = text.replace("a outstanding validation step", "an outstanding validation step")
    text = text.replace("primary primary", "primary")
    text = text.replace("Primary primary", "Primary")
    text = text.replace("outstanding outstanding", "outstanding")
    return text


def transform_markdown(source: str) -> str:
    source = source.split("\n", 1)[1]
    source = replace_span(
        source,
        "Facility counts can misdiagnose electricity recovery",
        "**Keywords:**",
        ABSTRACT_MD + "\n",
    )
    source = replace_literal(
        source,
        "**Keywords:** municipal solid waste; incineration; waste-to-energy; Japan;\n"
        "generator sizing; capacity factor; administrative record linkage",
        "**Keywords:** municipal solid waste, incineration, waste-to-energy, Japan,\n"
        "generator sizing, capacity factor",
    )
    source = replace_literal(
        source,
        "## 2. Literature Review and Analytical Foundation",
        STRUCTURE_MD + "## 2. Literature Review and Analytical Foundation",
    )
    source = source.replace(
        "## 2. Literature Review and Analytical Foundation",
        "## 2. Literature Review",
    ).replace("## 3. Data and Methods", "## 3. Methodology")
    source = replace_span(
        source,
        "For fiscal year $t$, let $N_t$ be all retained facility records,",
        "### 3.5 RQ2: engineering decomposition",
        RQ1_MD,
    )
    source = replace_span(
        source,
        "Two pooled component models are estimated by ordinary least squares",
        "#### 3.5.3 Common-control accounting decomposition",
        "Two pooled ordinary-least-squares models are estimated with standard "
        "errors clustered by administrative lineage (Wooldridge, 2010). The "
        "first models reported installed electrical capacity after adjustment "
        "for processing scale, start-year cohort, furnace count, technology "
        "groups, and fiscal year. The second models annual electrical capacity "
        "factor with the same adjustment set plus waste-processing utilization. "
        "The 2010-or-later start-year cohort is the reference group. Reported "
        "facility start year is an administrative cohort marker, not a verified "
        "generator-installation date. A separate gross-output model relates "
        "reported generation to annual throughput and installed capacity under "
        "the same cohort, technology, furnace-count, and year adjustments. "
        "Appendix A gives the full specifications.\n\n",
    )
    source = replace_span(
        source,
        "Assessing whether sizing makes a substantial contribution",
        "This common-control identity decomposition",
        "Four additional regressions use exactly the same rows and control "
        "variables for generator design intensity, capacity factor, waste "
        "utilization, and gross generation intensity. Because the four outcomes "
        "are algebraically connected, each adjusted gross-intensity cohort gap "
        "equals the generator-design component plus the capacity-factor "
        "component minus the waste-utilization component. Appendix A reports "
        "the formal regression system.\n\n",
    )
    source = replace_span(
        source,
        "The original download timestamp was not recorded.",
        "Parsing yields 23,599 raw rows.",
        "Each workbook is identified by its filename, byte size, parsed sheet, "
        "detected header row, field mapping, and SHA-256 hash. The original "
        "download timestamps were not recorded, so the hashes identify the "
        "files used in this study but do not reconstruct the publisher's full "
        "file history.\n\n",
    )
    source = replace_span(
        source,
        "### Data availability\n\n",
        "### Use of generative artificial intelligence",
        "### Data availability\n\n" + DATA_AVAILABILITY_MD,
    )
    source = source.replace(
        "That architecture gives a professor or later reviewer a clear foundation",
        "That architecture gives readers a clear foundation",
    )
    source = source.replace("### A.1 Engineering outcome models", "### A.2 Engineering outcome models")
    source = source.replace(
        "## Appendix A. Model coding and focal estimates\n\n",
        "## Appendix A. Model coding and focal estimates\n\n" + TECHNICAL_MD,
    )
    source = clean_language(source)

    shifted: list[str] = []
    for line in source.splitlines():
        if line.startswith("#### "):
            shifted.append("### " + line[5:])
        elif line.startswith("### "):
            shifted.append("## " + line[4:])
        elif line.startswith("## "):
            shifted.append("# " + line[3:])
        else:
            shifted.append(line)
    source = "\n".join(shifted).strip() + "\n"
    metadata = f"""---
title: "Coverage and Generator Sizing"
subtitle: "Electricity Recovery in Japan's Municipal Incinerator Fleet, FY2005–FY2024"
author:
  - Pann Phetra
  - "Student ID: 13223029"
  - "Supervisor: Prof. Han Ji"
  - College of Sustainability and Tourism
  - Ritsumeikan Asia Pacific University
date: "{THESIS_DATE}"
---

"""
    return metadata + source


def transform_tex(source: str) -> str:
    source = re.sub(r"(?m)^[ \t]*%.*(?:\n|$)", "", source)
    source = replace_literal(
        source,
        r"\documentclass[12pt,a4paper]{article}",
        r"\documentclass[12pt,letterpaper]{article}",
    )
    source = replace_literal(
        source,
        r"\usepackage[T1]{fontenc}" + "\n" + r"\usepackage[margin=1in]{geometry}",
        r"\usepackage[T1]{fontenc}" + "\n"
        r"\usepackage{tgtermes}" + "\n"
        r"\usepackage[top=1in,bottom=1in,left=1.25in,right=1.25in]{geometry}",
    )
    source = replace_literal(
        source,
        r"{\large 2026\par}",
        r"{\large " + THESIS_DATE + r"\par}",
    )
    source = replace_span(
        source,
        "Facility counts can misdiagnose electricity recovery",
        r"\end{abstract}",
        ABSTRACT_TEX,
    )
    source = replace_literal(
        source,
        "\\noindent\\textbf{Keywords:} municipal solid waste; incineration; waste-to-energy;\n"
        "Japan; generator sizing; capacity factor; administrative record linkage",
        "\\noindent\\textbf{Keywords:} municipal solid waste, incineration, waste-to-energy,\n"
        "Japan, generator sizing, capacity factor",
    )
    source = replace_literal(
        source,
        r"\section{Literature Review and Analytical Foundation}",
        STRUCTURE_TEX + r"\section{Literature Review and Analytical Foundation}",
    )
    source = source.replace(
        r"\section{Literature Review and Analytical Foundation}",
        r"\section{Literature Review}",
    ).replace(r"\section{Data and Methods}", r"\section{Methodology}")
    source = replace_span(
        source,
        "For fiscal year $t$, let $N_t$ be all retained facility records,",
        r"\subsection{RQ2: engineering decomposition",
        RQ1_TEX,
    )
    source = replace_span(
        source,
        "Two pooled component models are estimated by ordinary least squares",
        r"\subsubsection{Common-control accounting decomposition}",
        "Two pooled ordinary-least-squares models are estimated with standard "
        "errors clustered by administrative lineage (Wooldridge, 2010). The "
        "first models reported installed electrical capacity after adjustment "
        "for processing scale, start-year cohort, furnace count, technology "
        "groups, and fiscal year. The second models annual electrical capacity "
        "factor with the same adjustment set plus waste-processing utilization. "
        "The 2010-or-later start-year cohort is the reference group. Reported "
        "facility start year is an administrative cohort marker, not a verified "
        "generator-installation date. A separate gross-output model relates "
        "reported generation to annual throughput and installed capacity under "
        "the same cohort, technology, furnace-count, and year adjustments. "
        "Appendix A gives the full specifications.\n\n",
    )
    source = replace_span(
        source,
        "Assessing whether sizing makes a substantial contribution",
        "This common-control identity decomposition",
        "Four additional regressions use exactly the same rows and control "
        "variables for generator design intensity, capacity factor, waste "
        "utilization, and gross generation intensity. Because the four outcomes "
        "are algebraically connected, each adjusted gross-intensity cohort gap "
        "equals the generator-design component plus the capacity-factor "
        "component minus the waste-utilization component. Appendix A reports "
        "the formal regression system.\n\n",
    )
    source = replace_span(
        source,
        "The original download timestamp was not\nrecorded.",
        "Parsing yields 23,599 raw rows.",
        "Each workbook is identified by its filename, byte size, parsed sheet, "
        "detected header row, field mapping, and SHA-256 hash. The original "
        "download timestamps were not recorded, so the hashes identify the "
        "files used in this study but do not reconstruct the publisher's full "
        "file history.\n\n",
    )
    source = replace_span(
        source,
        "\\subsection*{Data availability}\n\n",
        r"\subsection*{Use of generative artificial intelligence",
        "\\subsection*{Data availability}\n\n" + DATA_AVAILABILITY_TEX,
    )
    source = source.replace(
        "That architecture gives a professor or later reviewer a clear foundation",
        "That architecture gives readers a clear foundation",
    )
    source = source.replace(
        r"\section{Model coding and focal estimates}" + "\n\n",
        r"\section{Model coding and focal estimates}" + "\n\n" + TECHNICAL_TEX,
    )
    return clean_language(source)


US_SPELLING = {
    "analyse": "analyze",
    "programmes": "programs",
    "programme": "program",
    "organisations": "organizations",
    "labelled": "labeled",
    "centred": "centered",
}


def swap(text: str, old: str, new: str) -> str:
    """Replace one phrase, tolerating line wrapping; the phrase must exist."""
    match = _find(text, old)
    return text[: match.start()] + new + text[match.end() :]


def apply_review_fixes(text: str, fmt: str) -> str:
    """Fixes from the final proofreading pass: references, dangling text, style."""
    md = fmt == "md"

    def ref(md_text: str, tex_text: str) -> str:
        return md_text if md else tex_text

    # Cite every table and figure in the text.
    text = swap(
        text,
        "revenue frontier across all years.",
        "revenue frontier across all years. "
        + ref("Table 1", r"Table~\ref{tab:comparators}")
        + " summarizes how each comparator is adapted.",
    )
    text = swap(
        text,
        "29.73% to 32.26%.",
        ref("29.73% to 32.26%. Table 3", r"29.73\% to 32.26\%. Table~\ref{tab:endpoint-composition}")
        + " reports every endpoint group.",
    )
    text = swap(
        text,
        "size than in annual capacity factor.",
        "size than in annual capacity factor. "
        + ref("Figure 2", r"Figure~\ref{fig:components}")
        + " summarizes this cohort evidence.",
    )
    if md:
        text = swap(text, "The table below separates", "Table 5 separates")
        text = swap(text, "Each row below uses", "Each row of Table 4 uses")

    # Text left dangling by the cuts.
    text = swap(
        text,
        "These checks examine whether the component interpretation survives",
        "Appendix B reports checks of whether the component interpretation survives",
    )
    for sentence in (
        "The four calendar eras contain 7, 4, 14, and 10 events, respectively.",
        "The four calendar eras contain 7, 4, 14, and 10 modeled events, respectively.",
        "Sizing is therefore mostly a between-asset design attribute, while annual "
        "capacity factor contains much more within-asset movement.",
    ):
        text, _ = drop_sentence(text, sentence)
    text = swap(
        text,
        "An accounting-consistency diagnostic compares gross-intensity specifications on "
        "the 5,806-row plausible-heating-value subset. In the baseline model",
        "In the diagnostic's baseline model",
    )
    text = swap(text, "probabilistic record linkage certain", "record linkage certain")

    # Layout and front matter.
    if md:
        text = text.replace("\n# Research transparency\n", "\n# Research Transparency\n")
    else:
        text = text.replace(
            "\\section*{Acknowledgements}\n",
            "\\section*{Acknowledgements}\n\\addcontentsline{toc}{section}{Acknowledgements}\n",
            1,
        )

    # US spelling in the body; reference titles keep their published form.
    references = text.index("# References" if md else r"\section*{References}")
    body, tail = text[:references], text[references:]
    for old, new in US_SPELLING.items():
        body = re.sub(rf"\b{old}\b", new, body)
        body = re.sub(rf"\b{old.capitalize()}\b", new.capitalize(), body)
    text = body + tail

    # A line ending in a hyphen would otherwise print as "word- word".
    return re.sub(r"(?<=[A-Za-z0-9])-\n(?=[A-Za-z0-9])", "-", text)


# Responses to the October 2026 examiner review; numbers come from
# output/examiner_sensitivities.md (code/analysis/09_examiner_sensitivities.py).
NEW_REFERENCES = {
    # (insert before this existing entry, markdown entry, LaTeX entry)
    "ang": (
        "Arai, K. (2015)",
        "Ang, B. W. (2004). Decomposition analysis for policymaking in energy: Which is\n"
        "the preferred method? *Energy Policy*, *32*(9), 1131-1139.\n"
        "https://doi.org/10.1016/S0301-4215(03)00076-4\n\n",
        "Ang, B. W. (2004). Decomposition analysis for policymaking in energy: Which is\n"
        "the preferred method? \\textit{Energy Policy}, \\textit{32}(9), 1131--1139.\n"
        "\\url{https://doi.org/10.1016/S0301-4215(03)00076-4}\n\n",
    ),
    "melitz": (
        "Ministry of Health and Welfare Japan. (1997)",
        "Melitz, M. J., & Polanec, S. (2015). Dynamic Olley-Pakes productivity\n"
        "decomposition with entry and exit. *The RAND Journal of Economics*, *46*(2),\n"
        "362-375. https://doi.org/10.1111/1756-2171.12088\n\n",
        "Melitz, M. J., \\& Polanec, S. (2015). Dynamic Olley-Pakes productivity\n"
        "decomposition with entry and exit. \\textit{The RAND Journal of Economics},\n"
        "\\textit{46}(2), 362--375. \\url{https://doi.org/10.1111/1756-2171.12088}\n\n",
    ),
}

PLAIN_TERMS = {
    "support-rich": "well-supported",
    "witnessed entry": "observed entry",
    "witnessed transition": "observed transition",
    "Event or event-lineage attacks": "Event or event-lineage deletions",
    "event attacks": "event deletions",
    "bounded integration claim": "integration claim",
}


def swap_if(text: str, old: str, new: str) -> str:
    """Like swap, but for wording that exists in only one output format."""
    try:
        return swap(text, old, new)
    except ValueError:
        return text


def apply_examiner_fixes(text: str, fmt: str) -> str:
    md = fmt == "md"

    # Fleet composition: an exact decomposition replaces "not additive" (4.1).
    text = swap(
        text,
        "It is not an additive decomposition and does not identify physical construction or closure because",
        "Appearing and disappearing records do not identify physical construction or closure because",
    )
    text = swap(
        text,
        "can also reflect reporting and identity history.",
        "can also reflect reporting and identity history. An exact decomposition (Melitz "
        + ("&" if md else r"\&")
        + " Polanec, 2015) splits the 19.50-point rise into 2.19 points from continuing "
        "lineages, 9.02 from appearing records, and 8.29 from disappearing records.",
    )
    text = swap_if(text, "conversion; it is not a formal additive decomposition.", "conversion.")
    text = swap_if(text, "composition; it is not a formal additive decomposition.", "composition.")
    text = swap_if(
        text,
        "but the comparison is not an additive decomposition and does not verify retrofit projects.",
        "and appearing and disappearing records supply 17.3 of the 19.5 points, but they are "
        "not verified openings or closures.",
    )
    text = swap_if(
        text,
        "the endpoint groups do not provide a formal additive decomposition or verify retrofit projects",
        "appearing and disappearing records supply 17.3 of the 19.5 points, but they are not "
        "verified openings or closures",
    )

    # Components: coupling, index-decomposition framing, cohort = age (4.3).
    text = swap(
        text,
        "summarizes this cohort evidence.",
        "summarizes this cohort evidence. Within a fiscal year, start-year cohort and "
        "plant age coincide, so these gaps combine design vintage, ageing, and survival.",
    )
    text = swap(
        text,
        "of log capacity-factor variation.",
        "of log capacity-factor variation. Capacity factor and generator size are "
        "mechanically linked: for a given heat input, a smaller generator runs closer to "
        "its rating, so the higher equal-utilization capacity factors of older cohorts "
        "partly mirror their smaller generators rather than showing better operation.",
    )
    text = swap(
        text,
        "sum exactly to the directly fitted log gross-intensity difference.",
        "sum exactly to the directly fitted log gross-intensity difference, a log-additive "
        "index decomposition of the kind used in energy analysis (Ang, 2004).",
    )

    # Limitations: municipal mergers (5.4).
    text = swap(
        text,
        "Stable administrative lineages remain inferred.",
        "Stable administrative lineages remain inferred, and the study period overlaps "
        "the Heisei municipal mergers, which changed municipality codes and names; "
        "matching on municipality may miss or mis-assign some links in merged areas.",
    )

    # Plain wording.
    for old, new in PLAIN_TERMS.items():
        text = text.replace(old, new)

    # Make room for the additions: provenance detail to Appendix A.
    text, provenance = take_between(text, "The provenance audit records all 20", "Parsing yields 23,599 raw rows.")
    text = insert_before(
        text,
        "Parsing yields 23,599 raw rows.",
        to_format(
            "Appendix B.4 records each workbook's hash, header row, and field mapping. "
            "Sold-electricity and sales-revenue fields are missing for FY2005-FY2017, one "
            "reason the outcome is gross generation rather than net export or revenue.\n\n",
            fmt,
        ),
    )
    provenance_section = heading(2, "B.4", "Source workbook provenance", fmt) + provenance.strip() + "\n\n"
    if md:
        text = text.rstrip() + "\n\n" + provenance_section
    else:
        text = text.replace(r"\end{document}", provenance_section + r"\end{document}")

    # References: new sources and APA retrieval dates.
    references = text.index("# References" if md else r"\section*{References}")
    head, tail = text[:references], text[references:]
    for before, md_entry, tex_entry in NEW_REFERENCES.values():
        tail = insert_before(tail, before, md_entry if md else tex_entry)
    tail = re.sub(
        r"(\\url\{[^}]+\}|https?://\S+?)\s+\(accessed\s+(\d+)\s+(\w+)\s+(\d{4})\)\.?",
        r"Retrieved \3 \2, \4, from \1",
        tail,
    )
    return head + tail


# The first-entry question was dropped in October 2026 on Prof. Han Ji's
# advice; the professor sources now ask two questions (coverage; generator
# sizing). The entry-model code and outputs stay in the repository but are not
# reported. This guard stops the build if entry material comes back.
ENTRY_LEFTOVERS = (
    "Firth", "RQ3", "odds ratio", "first-entry", "risk set", "entry model",
    "transition inferences", "first entry", "first reported entry", "Figure 3",
    "Table B.1", "entry-specifications", "fig:entry", "fig:pathways", "tab:appendix-entry",
)


def check_no_entry_material(text: str, fmt: str) -> str:
    flat = re.sub(r"\s+", " ", text)
    found = [w for w in ENTRY_LEFTOVERS if w.lower() in flat.lower()]
    if found:
        where = [flat[max(0, flat.lower().index(w.lower()) - 120): flat.lower().index(w.lower()) + 60]
                 for w in found]
        raise ValueError(f"Entry material in the {fmt} thesis: {found}\n" + "\n---\n".join(where))
    return text


def ref_fmt(fmt: str, md_text: str, tex_text: str) -> str:
    return md_text if fmt == "md" else tex_text


def validate_visible_language(label: str, text: str) -> None:
    failures = []
    for name, pattern in BANNED_VISIBLE_PATTERNS.items():
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            failures.append(f"{name}: {match.group(0)!r}")
    for name, pattern in REQUIRED_VISIBLE_PATTERNS.items():
        if not re.search(pattern, re.sub(r"\s+", " ", text)):
            failures.append(f"missing {name}")
    if failures:
        raise ValueError(f"{label} fails assignment language checks: {failures}")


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
        str(OUT_MD),
        "--from=markdown+tex_math_dollars+tex_math_single_backslash+raw_tex",
        "--to=docx",
        "--standalone",
        "--toc",
        "--toc-depth=3",
        f"--reference-doc={TEMPLATE_DOCX}",
        f"--resource-path={OUT_DIR}:{ROOT / 'paper' / 'figures'}",
        f"--output={OUT_DOCX}",
    ]
    subprocess.run(command, cwd=OUT_DIR, check=True)
    strip_docx_comments(OUT_DOCX)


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


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    markdown = check_no_entry_material(apply_examiner_fixes(apply_review_fixes(
        apply_word_cuts(transform_markdown(SOURCE_MD.read_text(encoding="utf-8")), "md"), "md"
    ), "md"), "md")
    latex = check_no_entry_material(apply_examiner_fixes(apply_review_fixes(
        apply_word_cuts(transform_tex(SOURCE_TEX.read_text(encoding="utf-8")), "tex"), "tex"
    ), "tex"), "tex")
    validate_visible_language("assignment Markdown", markdown)
    validate_visible_language("assignment LaTeX", latex)
    validate_examiner_numbers("assignment Markdown", markdown)
    validate_examiner_numbers("assignment LaTeX", latex)
    OUT_MD.write_text(markdown, encoding="utf-8")
    OUT_TEX.write_text(latex, encoding="utf-8")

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
