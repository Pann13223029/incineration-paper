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

FIGURE_SCRIPTS = [
    ROOT / "paper" / "figures" / "build_figure1_two_part_framework.py",
    ROOT / "paper" / "figures" / "build_figure2_selective_transition.py",
    ROOT / "paper" / "figures" / "build_figure3_efficiency_structure.py",
    ROOT / "paper" / "figures" / "build_figure4_post_entry_trajectories.py",
    ROOT / "paper" / "figures" / "build_figure_entry_sample_flow.py",
    ROOT / "paper" / "figures" / "build_thesis_entry_support.py",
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
formal definitions and accounting expressions are consolidated in Appendix B.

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
formal definitions and accounting expressions are consolidated in Appendix B.

"""

TECHNICAL_MD = r"""### B.1 Coverage and component formulas

This appendix gives the formal definitions behind the coverage, entry, and
component analyses.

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

Firth estimation maximizes

\[
\ell_F(\boldsymbol{\theta})=\ell(\boldsymbol{\theta})+
\frac{1}{2}\log\left|\mathcal{I}(\boldsymbol{\theta})\right|.
\]

The predefined processing-scale contrast and standardized annual risk are

\[
OR_{300:100}=\exp(\beta_C\log 2),\qquad
\bar p(c)=\frac{1}{n}\sum_{i,t}
\operatorname{logit}^{-1}\{\mathbf{x}_{it}(c)'\hat{\boldsymbol\theta}\}.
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

This appendix gives the formal definitions behind the coverage, entry, and
component analyses.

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
Firth estimation maximizes
\[
\ell_F(\boldsymbol{\theta})=\ell(\boldsymbol{\theta})+
\frac{1}{2}\log\left|\mathcal{I}(\boldsymbol{\theta})\right|.
\]
The predefined processing-scale contrast and standardized annual risk are
\[
OR_{300:100}=\exp(\beta_C\log 2),\qquad
\bar p(c)=\frac{1}{n}\sum_{i,t}
\operatorname{logit}^{-1}\!\left\{\mathbf{x}_{it}(c)'
\hat{\boldsymbol\theta}\right\}.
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
coverage, entry, and engineering performance into one statistic. This thesis
deterministically links 23,593 Japanese municipal-incinerator records from
fiscal year (FY) 2005 to FY2024 into 1,690 stable administrative lineages. In
FY2024, 41.1% of records reported installed electrical capacity, yet
positive-output facilities handled 80.1% of recorded waste throughput and
installed-capacity facilities represented 70.5% of processing design capacity.
The all-record installed-capacity share rose by 19.5 percentage points from
FY2005 but by only 2.2 points among 732 lineages observed at both endpoints;
appearing and disappearing records account for the rest. First reported
capacity entry was rare: the primary bias-reduced (Firth) discrete-time model
contained 35 events. Standardized annual entry risk rose from 0.68 to 3.29 per
1,000 facility-years between 24 and 120 tonnes per day of processing capacity.
The scale association survived continuity, functional-form, geographic, and
event-influence checks, but roughly halved when continuous operation was held
fixed. Among 6,511 engineering-valid generator-years, adjusted installed
capacity was 79.1%, 58.6%, and 23.5% lower in pre-1990, 1990s, and 2000s
start-year cohorts than in the 2010-or-later cohort, while annual
capacity-factor proxies were not uniformly lower; these cohort gaps combine
design vintage, ageing, and survival. Installed sizing was the largest
accounting component of each older cohort's gap in gross generation per tonne.
The contribution is a three-margin national diagnosis; it does not identify
physical projects or causal effects.
"""

ABSTRACT_TEX = ABSTRACT_MD.replace("%", r"\%")

STRUCTURE_MD = """The remainder of the thesis is organized as follows. Section 2 reviews
research on waste-to-energy within the waste hierarchy, Japan's municipal
context, the measurement of energy-recovery performance, and infrastructure
persistence, and identifies the research gap. Section 3 describes the data, the
reconstruction of facility lineages, and the methods used for each research
question. Section 4 reports the results for RQ1 to RQ3 in turn. Section 5
interprets the findings and discusses their implications and limitations.
Section 6 concludes. Appendix A presents an exploratory post-entry comparison,
Appendix B gives the formal model definitions and coefficient tables, and
Appendix C documents the lineage algorithm, engineering bounds, and additional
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
# full text; these cuts move technical detail to Appendix C, replace prose that
# repeats a table, and state each standard caveat once.

SIGNIFICANCE_MD = """The significance is threefold. Academically, the thesis shows how coverage,
entry, and generator performance can be studied together without collapsing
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
matching margin but strong evidence; the entry and component analyses
therefore include identity-certain sensitivities that exclude all 14 lineages.
Appendix C gives the full algorithm, match-audit counts, executable tests, and
the blinded clerical-review packet, whose independent completion remains
outstanding.

"""

SENSITIVITY_MD = """The broad exact-year frame is primary. The prior-operation,
same-asset-episode, and identity-certain frames, the expanded 11-parameter Firth
model, and conventional logit and complementary log-log fits are sensitivities.
Three further diagnostics keep the five-parameter structure: the capacity term
is replaced by $\\log(1+C)$ or linear $C/100$; the model is refitted after
omitting each of the 21 prefectures containing an event; and it is fitted to
the two-prior-year reporting-state frame. These use model-based intervals and
do not replace the bootstrap interval for the primary model. A design audit
also reports predictor correlations and variance inflation factors (VIFs),
because calendar time and elapsed risk tend to rise together. {TABLE4} lists
every check and its purpose.

"""

ENTRY_DIAGNOSTICS_MD = """{TABLE4} shows that no single check reverses the scale ordering. Deleting or
reclassifying each event or event lineage leaves the odds ratio between 6.12 and
7.30; alternative capacity forms give 4.22-5.01; leave-one-prefecture fits give
6.14-7.18; and the stricter reporting-state frame gives 6.21. Calendar time and
logged elapsed risk are correlated at 0.909 (VIFs 5.76 and 6.15), so those
temporal terms are not interpreted separately, but the processing-scale VIF is
only 1.10 and its correlations with the time terms are 0.013 and 0.039.

"""

COMPONENT_DIAGNOSTICS_MD = """Appendix C reports a specification diagnostic, rank persistence, and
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
generator comparison into an explanation of adoption. The thesis shows that the
three questions can be studied together without collapsing their estimands, and
that identity reconstruction is part of the research design: transition
estimates depend on which annual records are considered continuous.

**Implications for practice.** Monitoring should report facility, throughput,
and design-capacity coverage together. The Ministry's headline count, 41.9% of
incinerators generating electricity, could be published alongside throughput
coverage: in FY2024 the 469 operating non-generators processed 6.14 million
tonnes, 19.9% of recorded waste, which is the volume any further expansion of
generation would address. Prefectural consolidation plans, which target
continuous plants of 300 t/day or more, could be monitored with the same three
measures. Screening can treat processing scale as
a marker for further feasibility work, but should not use an age-only rule.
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

CONCLUSION_MD = """Japan's municipal-incineration fleet looks different at three margins. At the
coverage margin, installed capacity appears in 41.1% of FY2024 records, yet
positive-output facilities handle 80.1% of throughput and installed-capacity
facilities hold 70.5% of processing design capacity; the 19.50-point all-record
rise since FY2005 is only 2.19 points among endpoint-common lineages, consistent
with a substantial fleet-composition contribution. At the transition margin,
first reported entry is rare and rises with processing scale, from 0.68 to 3.29
entries per 1,000 facility-years across the well-supported 24-120 t/day range;
the scale association roughly halves, but remains, once continuous operation is
held fixed, and age is continuity-sensitive. At the component margin, older start-year
cohorts have much smaller installed generators but not uniformly lower annual
capacity factors, so sizing is the largest accounting component of their
gross-intensity gaps.

The contribution is a three-margin diagnostic: reconstruct lineages before
transitions, separate counts from covered activity, and separate installed
design from annual use. None of these associations is causal. Future research
should verify the 35 modeled entry events with commissioning or procurement
records, add net-export, useful-heat, cost, and waste-composition data to
characterize performance, and, once policy exposure is observed, evaluate the
effects of feed-in tariffs, subsidies, and facility consolidation.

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
    "This boundary is consequential: an association between size and entry is "
    "evidence about observed selection in the fleet, not proof that size alone "
    "caused adoption or that every large non-generator should be retrofitted.",
    "It describes those profiles; it does not estimate what would happen if a "
    "municipality physically enlarged or aged a facility.",
    "The resulting values are adjusted descriptions of the observed risk "
    "population, not effects of physically enlarging a facility.",
    "This sparse count is central to interpretation.",
    "The Firth model addresses finite-estimate and first-order bias problems, "
    "but it cannot create information that the panel does not contain.",
    "These coefficients describe annual use of installed kW.",
    "They do not show that utilization has an independent positive association "
    "with gross MWh/t after generator sizing is represented.",
    "These exact conditional sums are accounting attribution, not causal mediation.",
    "The outcome remains first reported positive installed capacity within an "
    "administrative lineage, not a verified retrofit, construction start, or "
    "causal response to changing capacity.",
    "The exact component sum is reconciliation by construction, not independent "
    "evidence, and the small pathway comparison remains a hypothesis-generating "
    "appendix rather than an answer to RQ3.",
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
        return text.replace("{TABLE4}", "Table 4").replace("{BRIEF}", RELATED_WORK_BRIEF)
    text = text.replace("%", r"\%")
    text = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", text, flags=re.S)
    text = re.sub(r"(?<!\\)\*(.+?)\*", r"\\emph{\1}", text, flags=re.S)
    text = re.sub(r"(?<=\d)-(?=\d)", "--", text)
    # Paths are inserted after the en-dash conversion so "5-2" stays literal.
    return text.replace("{TABLE4}", r"Table~\ref{tab:entry-specifications}").replace(
        "{BRIEF}", rf"\url{{{RELATED_WORK_BRIEF}}}"
    )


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
        pick("**Reader map for the three research questions**",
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
    # clerical packet to Appendix C.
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

    # Section 3.5.4: Table 4 already lists each check.
    text = cut_between(
        text,
        "The remaining checks ask whether the scale profile",
        pick("## 3.6 RQ3", r"\subsection{RQ3"),
        to_format(SENSITIVITY_MD, fmt),
    )

    # Section 3.6: move the bounds rationale and the component diagnostics to
    # Appendix C.
    component_models = pick(
        "### 3.6.2 Primary component models", r"\subsubsection{Primary component models}"
    )
    text, bounds_detail = take_between(
        text, "These thresholds are broad plausibility screens", component_models
    )
    text = insert_before(
        text,
        component_models,
        "Appendix C explains these plausibility bounds and their conservative and "
        "broad alternatives.\n\n",
    )
    text, diagnostic_methods = take_between(
        text, "A specification diagnostic compares", "Finally, event pathways are classified"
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
        "The prior-operation, same-episode, and identity-certain 300-versus-100",
        "The broad",
        "",
    )
    text = cut_between(
        text,
        pick("Event influence is small", "Reclassifying each event leaves scale"),
        pick("**Table 4.", r"\begin{table}[!htbp]"),
        ("" if md else "\n\n") + to_format(ENTRY_DIAGNOSTICS_MD, fmt),
    )
    text = cut_between(
        text,
        pick("The table distinguishes bootstrap", r"Table~\ref{tab:entry-specifications} distinguishes"),
        pick("![Figure 3.", r"\begin{figure}[H]"),
        "",
    )
    text = cut_between(
        text,
        "The supported RQ2 conclusion is narrow",
        pick("## 4.3 RQ3", r"\FloatBarrier"),
        "",
    )
    text = cut_between(
        text,
        "The RQ3 conclusion rests first on separate",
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
    text = cut_between(
        text,
        "The transition model adds a separate correction",
        pick("## 5.2 Direct answers to the research questions",
             r"\subsection{Direct answers to the research questions}"),
        "",
        keep_end=False,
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

    # Appendix C collects the moved technical detail.
    appendix = (
        heading(1, "Appendix C.", "Additional methods and diagnostics", fmt)
        + heading(2, "C.1", "Lineage reconstruction details", fmt)
        + "This appendix documents the lineage resolver summarized in Section 3.2. "
        + lineage_detail.strip()
        + "\n\n"
        + heading(2, "C.2", "Engineering plausibility bounds", fmt)
        + bounds_detail.strip()
        + "\n\n"
        + heading(2, "C.3", "Additional engineering diagnostics", fmt)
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
        "### 3.5 RQ2: sparse first-entry model",
        RQ1_MD,
    )
    source = replace_span(
        source,
        "Ordinary maximum-likelihood logit is vulnerable",
        "Four frames are fitted.",
        "With only 35 modeled events, ordinary maximum-likelihood logistic "
        "regression can be biased or produce unstable estimates when predictors "
        "nearly separate events from non-events. Firth logistic regression is "
        "therefore used because it reduces small-sample bias and retains finite "
        "estimates under separation (Firth, 1993; Heinze & Schemper, 2002). "
        "Uncertainty is evaluated with 1,999 cluster-bootstrap replications that "
        "resample complete administrative lineages, preserving repeated "
        "observations from the same lineage. The penalized likelihood is shown "
        "in Appendix B.\n\n",
    )
    source = replace_span(
        source,
        "For an intuitive scale contrast, the odds ratio comparing 300 with 100 t/day is",
        "The revision-frozen 300-versus-100 contrast",
        "The 300-versus-100 t/day odds ratio is calculated from the fitted "
        "processing-scale coefficient. To show that entry remains uncommon in "
        "absolute terms, fitted annual probabilities are also averaged over "
        "the observed distributions of age, calendar year, and elapsed risk. "
        "This standardization changes only the capacity value while retaining "
        "the other observed predictors. The resulting values are adjusted "
        "descriptions of the observed risk population, not effects of "
        "physically enlarging a facility. Appendix B gives the formulas.\n\n",
    )
    source = replace_span(
        source,
        "Two pooled component models are estimated by ordinary least squares",
        "#### 3.6.3 Common-control accounting decomposition",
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
        "Appendix B gives the full specifications.\n\n",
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
        "component minus the waste-utilization component. Appendix B reports "
        "the formal regression system.\n\n",
    )
    source = replace_span(
        source,
        "An internal\nmodel-decision memo documented",
        "Technology and geography",
        "The five-parameter specification was selected to remain proportionate "
        "to the 35 available events. An expanded 11-parameter model is retained "
        "as a sensitivity rather than treated as the primary model. ",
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
    source = source.replace(
        "### B.1 First-entry model", "### B.2 First-entry model"
    ).replace("### B.2 Engineering outcome models", "### B.3 Engineering outcome models")
    source = source.replace(
        "## Appendix B. Model coding and focal estimates\n\n",
        "## Appendix B. Model coding and focal estimates\n\n" + TECHNICAL_MD,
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
title: "Three Margins of Electricity Recovery"
subtitle: "Coverage, Reported Entry, and Generator Sizing in Japan's Municipal Incinerator Fleet, FY2005–FY2024"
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
        r"\subsection{RQ2: sparse first-entry model}",
        RQ1_TEX,
    )
    source = replace_span(
        source,
        "Ordinary maximum-likelihood logit is vulnerable",
        "Four frames are fitted.",
        "With only 35 modeled events, ordinary maximum-likelihood logistic "
        "regression can be biased or produce unstable estimates when predictors "
        "nearly separate events from non-events. Firth logistic regression is "
        "therefore used because it reduces small-sample bias and retains finite "
        "estimates under separation (Firth, 1993; Heinze \\& Schemper, 2002). "
        "Uncertainty is evaluated with 1,999 cluster-bootstrap replications that "
        "resample complete administrative lineages, preserving repeated "
        "observations from the same lineage. The penalized likelihood is shown "
        "in Appendix B.\n\n",
    )
    source = replace_span(
        source,
        "For an intuitive scale contrast, the odds ratio comparing 300 with 100 t/day is",
        "The revision-frozen 300-versus-100 contrast",
        "The 300-versus-100 t/day odds ratio is calculated from the fitted "
        "processing-scale coefficient. To show that entry remains uncommon in "
        "absolute terms, fitted annual probabilities are also averaged over "
        "the observed distributions of age, calendar year, and elapsed risk. "
        "This standardization changes only the capacity value while retaining "
        "the other observed predictors. The resulting values are adjusted "
        "descriptions of the observed risk population, not effects of "
        "physically enlarging a facility. Appendix B gives the formulas.\n\n",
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
        "Appendix B gives the full specifications.\n\n",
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
        "component minus the waste-utilization component. Appendix B reports "
        "the formal regression system.\n\n",
    )
    source = replace_span(
        source,
        "An internal model-decision memo documented",
        "Technology and geography",
        "The five-parameter specification was selected to remain proportionate "
        "to the 35 available events. An expanded 11-parameter model is retained "
        "as a sensitivity rather than treated as the primary model. ",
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
        "denominators from being blended.",
        "denominators from being blended. "
        + ref("Figure 2", r"Figure~\ref{fig:entry-flow}")
        + " shows how the entry-model sample is built.",
    )
    text = swap(
        text,
        "29.73% to 32.26%.",
        ref("29.73% to 32.26%. Table 3", r"29.73\% to 32.26\%. Table~\ref{tab:endpoint-composition}")
        + " reports every endpoint group.",
    )
    if not md:
        text = swap(
            text,
            "representative translation of the model.",
            r"representative translation of the model. Figure~\ref{fig:entry} shows "
            "the difference in support.",
        )
    text = swap(
        text,
        "size than in annual capacity factor.",
        "size than in annual capacity factor. "
        + ref("Figure 4", r"Figure~\ref{fig:components}")
        + " summarizes this cohort evidence.",
    )
    if md:
        text = swap(text, "The table below separates", "Table 6 separates")
        text = swap(text, "Each row below uses", "Each row of Table 5 uses")
    text = swap(
        text,
        ref("Sections 3.5.1-3.5.3 define the models and variables; Tables 4-5 and "
            "Appendix Tables B1-B2",
            "Sections 3.5.1--3.5.3 define the models and variables; Tables 4--5 and "
            "Appendix Tables B1--B2"),
        ref("Sections 3.5-3.6 define the models and variables; Tables 4-5 and "
            "Appendix Tables B.1-B.2",
            "Sections 3.5--3.6 define the models and variables; Tables 4--5 and "
            "Appendix Tables B.1--B.2"),
    )

    # Text left dangling by the cuts.
    text = swap(
        text,
        "These checks examine whether the component interpretation survives",
        "Appendix C reports checks of whether the component interpretation survives",
    )
    text = swap(
        text,
        "Finally, event pathways are classified",
        "Finally, for the exploratory comparison in Appendix A, event pathways are classified",
    )
    text = swap(
        text,
        "Finally, the pathway contrast is small",
        "Finally, the exploratory pathway contrast in Appendix A is small",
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
        text = swap(
            text,
            "\\clearpage\n\\begingroup\n\\scriptsize\n\\setlength{\\tabcolsep}{2.4pt}",
            "\\begingroup\n\\scriptsize\n\\setlength{\\tabcolsep}{2.4pt}",
        )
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
CONSOLIDATION_MD = """Facility scale has also been an explicit policy target. In 1997 the Ministry of
Health and Welfare asked every prefecture, mainly to cut dioxin emissions, to
group municipalities into blocks able to run continuous incinerators of 300
t/day or more, with 100 t/day as the minimum, and noted that continuous
operation allows efficient power generation (Ministry of Health and Welfare
Japan, 1997). The Ministry of the Environment renewed the policy in 2019,
reporting that incinerators fell from 1,769 in FY1998 to 1,120 in FY2016 while
average capacity rose from 109 to 161 t/day (Ministry of the Environment Japan,
2019). Consolidation is therefore a rival explanation for both fleet turnover
and the association between scale and generator entry. The thesis treats it as
context, not as an estimated effect.

"""

ENTRY_COMPOSITION_MD = """Two further checks test what the scale association contains. First, keeping
the 20 events with a negative prior-year reported age, through a missing-age
indicator or by dropping the age term, gives odds ratios of 7.64 (95% CI
5.46-14.13) and 6.70 (4.87-11.38) across all 55 events. Second, prior-year
continuous operation precedes 31 of the 35 modeled events; adding it lowers
the scale odds ratio to 3.85 (1.89-8.76), while continuously operated plants
have about four times the entry odds (3.94; 1.43-17.98). Processing scale and
continuous operation are therefore bundled, as the 1997 consolidation policy
intended: the scale association remains positive but roughly halves once
operating mode is held fixed. These checks use 499 whole-lineage bootstrap
replications. Across all specifications the 300-versus-100 t/day odds ratio
ranges from 3.85 to 7.64. Intercept-corrected Firth predictions (Puhr et al.,
2017) lower the standardized risks by 6-7%, for example from 3.29 to 3.07
entries per 1,000 facility-years at 120 t/day; the mean Firth prediction of
2.47 per 1,000 compares with an observed 2.31.

"""

NEW_REFERENCES = {
    # (insert before this existing entry, markdown entry, LaTeX entry)
    "ang": (
        "Astrup, T., M",
        "Ang, B. W. (2004). Decomposition analysis for policymaking in energy: Which is\n"
        "the preferred method? *Energy Policy*, *32*(9), 1131-1139.\n"
        "https://doi.org/10.1016/S0301-4215(03)00076-4\n\n",
        "Ang, B. W. (2004). Decomposition analysis for policymaking in energy: Which is\n"
        "the preferred method? \\textit{Energy Policy}, \\textit{32}(9), 1131--1139.\n"
        "\\url{https://doi.org/10.1016/S0301-4215(03)00076-4}\n\n",
    ),
    "melitz_mhw": (
        "Ministry of the Environment Japan. (n.d.)",
        "Melitz, M. J., & Polanec, S. (2015). Dynamic Olley-Pakes productivity\n"
        "decomposition with entry and exit. *The RAND Journal of Economics*, *46*(2),\n"
        "362-375. https://doi.org/10.1111/1756-2171.12088\n\n"
        "Ministry of Health and Welfare Japan. (1997). *Gomi shori no kōikika keikaku ni\n"
        "tsuite* [On wide-area planning for municipal waste processing] (Eikan No. 173).\n"
        "https://www.env.go.jp/recycle/waste/3r_network/7_misc/koikika.pdf\n\n",
        "Melitz, M. J., \\& Polanec, S. (2015). Dynamic Olley-Pakes productivity\n"
        "decomposition with entry and exit. \\textit{The RAND Journal of Economics},\n"
        "\\textit{46}(2), 362--375. \\url{https://doi.org/10.1111/1756-2171.12088}\n\n"
        "Ministry of Health and Welfare Japan. (1997). \\textit{Gomi shori no k\\=oikika\n"
        "keikaku ni tsuite} [On wide-area planning for municipal waste processing]\n"
        "(Eikan No. 173). \\url{https://www.env.go.jp/recycle/waste/3r_network/7_misc/koikika.pdf}\n\n",
    ),
    "moe2019": (
        "Ministry of the Environment Japan. (2026)",
        "Ministry of the Environment Japan. (2019). *Jizoku kanō na tekisei shori no\n"
        "kakuho ni muketa gomi shori no kōikika oyobi gomi shori shisetsu no shūyakuka\n"
        "ni tsuite* [On wide-area processing and the consolidation of waste treatment\n"
        "facilities] (Kanjun-Tekihatsu No. 1903293).\n"
        "https://www.env.go.jp/hourei/11/000652.html\n\n",
        "Ministry of the Environment Japan. (2019). \\textit{Jizoku kan\\=o na tekisei shori\n"
        "no kakuho ni muketa gomi shori no k\\=oikika oyobi gomi shori shisetsu no\n"
        "sh\\=uyakuka ni tsuite} [On wide-area processing and the consolidation of waste\n"
        "treatment facilities] (Kanjun-Tekihatsu No. 1903293).\n"
        "\\url{https://www.env.go.jp/hourei/11/000652.html}\n\n",
    ),
    "puhr": (
        "Sakai, S., Ikematsu",
        "Puhr, R., Heinze, G., Nold, M., Lusa, L., & Geroldinger, A. (2017). Firth's\n"
        "logistic regression with rare events: Accurate effect estimates and\n"
        "predictions? *Statistics in Medicine*, *36*(14), 2302-2317.\n"
        "https://doi.org/10.1002/sim.7273\n\n",
        "Puhr, R., Heinze, G., Nold, M., Lusa, L., \\& Geroldinger, A. (2017). Firth's\n"
        "logistic regression with rare events: Accurate effect estimates and\n"
        "predictions? \\textit{Statistics in Medicine}, \\textit{36}(14), 2302--2317.\n"
        "\\url{https://doi.org/10.1002/sim.7273}\n\n",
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

    # Policy context the examiner found missing (Section 2.2).
    text = insert_before(text, "Scale is important in this literature", to_format(CONSOLIDATION_MD, fmt))

    # Disclose where the 20 unmodeled events go (Section 3.3).
    text = swap(
        text,
        "the exact-year model; none of those 22 rows contains an event.",
        "the exact-year model; none of those 22 rows contains an event. The 120 dropped "
        "rows hold 20 of the 55 descriptive events, all with a negative prior-year "
        "reported age, so the primary model describes entry among lineages with a valid "
        "prior-year age; Section 4.2 reports models that keep these events.",
    )

    # Entry: operating mode, all-event fits, FLIC (Section 4.2).
    text = insert_before(
        text,
        ref_fmt(fmt, "**Table 4.", r"\begin{table}[!htbp]"),
        to_format(ENTRY_COMPOSITION_MD, fmt),
    )
    extra_rows = ref_fmt(
        fmt,
        "| All 55 events (age indicator; no age term) | 55 events | 7.64; 6.70 | "
        "Keeps negative-age events; 499 bootstraps |\n"
        "| Plus prior-year continuous operation | 35 events | 3.85 (1.89-8.76) | "
        "Operating-mode confounding; 499 bootstraps |\n",
        "All 55 events & 55 & 7.64; 6.70 & Keeps negative-age events; 499 "
        "bootstraps \\\\\nPlus continuous operation & 35 & 3.85 (1.89--8.76) & "
        "Operating-mode confounding; 499 bootstraps \\\\\n",
    )
    text = insert_before(
        text,
        ref_fmt(fmt, "| Event or event-lineage attacks", "Event or event-lineage attacks &"),
        extra_rows,
    )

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

    # Make room for the additions: provenance detail to Appendix C, and the
    # pathway method next to the Appendix A comparison it describes.
    text, provenance = take_between(text, "The provenance audit records all 20", "Parsing yields 23,599 raw rows.")
    text = insert_before(
        text,
        "Parsing yields 23,599 raw rows.",
        to_format(
            "Appendix C.4 records each workbook's hash, header row, and field mapping. "
            "Sold-electricity and sales-revenue fields are missing for FY2005-FY2017, one "
            "reason the outcome is gross generation rather than net export or revenue.\n\n",
            fmt,
        ),
    )
    text, pathway = take_between(
        text,
        "Finally, for the exploratory comparison in Appendix A, event pathways are classified",
        ref_fmt(fmt, "# 4. Results", r"\section{Results}"),
    )
    text = insert_before(
        text,
        ref_fmt(fmt, "# 4. Results", r"\section{Results}"),
        "Appendix A describes an exploratory comparison of entry pathways.\n\n",
    )
    pathway = pathway.replace(
        "Finally, for the exploratory comparison in Appendix A, event pathways are classified",
        "Event pathways are classified",
    )
    appendix_a = _find(text, "Exploratory post-entry pathway comparison")
    after_heading = text.index("\n", appendix_a.end()) + 1
    text = text[:after_heading] + "\n" + pathway.strip() + "\n\n" + text[after_heading:]
    provenance_section = heading(2, "C.4", "Source workbook provenance", fmt) + provenance.strip() + "\n\n"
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
    """Fail when examiner-review numbers in the text drift from output/examiner_sensitivities.csv."""
    import csv

    with open(EXAMINER_CSV, encoding="utf-8") as handle:
        rows = {row["check"]: row for row in csv.DictReader(handle)}
    flat = re.sub(r"\s+", " ", text.replace("--", "-").replace("–", "-"))

    def num(value: str) -> str:
        return f"{float(value):.2f}"

    def interval(low: str, high: str) -> str:
        return f"{num(low)}-{num(high)}"

    models = [row for name, row in rows.items() if row["odds_ratio_300_vs_100"]]
    continuous = rows["Primary + prior-year continuous operation"]
    expected = [
        num(rows["All events, missing-age indicator"]["odds_ratio_300_vs_100"]),
        interval(rows["All events, missing-age indicator"]["bootstrap_ci_low"],
                 rows["All events, missing-age indicator"]["bootstrap_ci_high"]),
        num(rows["All events, no age term"]["odds_ratio_300_vs_100"]),
        interval(rows["All events, no age term"]["bootstrap_ci_low"],
                 rows["All events, no age term"]["bootstrap_ci_high"]),
        f"{num(continuous['odds_ratio_300_vs_100'])} "
        f"({interval(continuous['bootstrap_ci_low'], continuous['bootstrap_ci_high'])})",
        f"{num(continuous['continuous_operation_odds_ratio'])}; "
        f"{interval(continuous['continuous_operation_ci_low'], continuous['continuous_operation_ci_high'])}",
        f"ranges from {min(float(r['odds_ratio_300_vs_100']) for r in models):.2f} "
        f"to {max(float(r['odds_ratio_300_vs_100']) for r in models):.2f}",
        f"from {num(rows['Standardized risk at 120 t/day']['firth_per_1000'])} "
        f"to {num(rows['Standardized risk at 120 t/day']['flic_per_1000'])}",
        num(rows["Mean predicted vs observed annual risk"]["firth_per_1000"]),
        num(rows["Mean predicted vs observed annual risk"]["flic_per_1000"]),
    ]
    expected += [
        num(rows[f"Composition: {part} (points)"]["value"])
        for part in ("total change", "continuing lineages", "appearing records", "disappearing records")
    ]
    missing = [value for value in expected if value not in flat]

    stated = re.search(r"lower the standardized risks by (\d+)-(\d+)\\?%", flat)
    reductions = [
        100 * (1 - float(row["flic_per_1000"]) / float(row["firth_per_1000"]))
        for name, row in rows.items()
        if name.startswith("Standardized risk")
    ]
    if not stated:
        missing.append("FLIC reduction range")
    elif not all(int(stated[1]) <= r <= int(stated[2]) for r in reductions):
        missing.append(f"FLIC reductions {min(reductions):.1f}-{max(reductions):.1f}%")
    if missing:
        raise SystemExit(f"{label}: examiner numbers do not match {EXAMINER_CSV.name}: {missing}")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    markdown = apply_examiner_fixes(apply_review_fixes(
        apply_word_cuts(transform_markdown(SOURCE_MD.read_text(encoding="utf-8")), "md"), "md"
    ), "md")
    latex = apply_examiner_fixes(apply_review_fixes(
        apply_word_cuts(transform_tex(SOURCE_TEX.read_text(encoding="utf-8")), "tex"), "tex"
    ), "tex")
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
