# Mock Examination, 23 October 2026

An independent "examiner" agent attacked the submission version of the thesis
and the progress-report deck against the seven APU criteria. A separate
"supervisor" agent defended each point from the text and `output/`. Quick
checks from the defense were then re-run in the pipeline with whole-lineage
bootstrap (`code/analysis/09_examiner_sensitivities.py`, results in
`output/examiner_sensitivities.md`).

## Verdicts and actions

| # | Examiner point | Verdict | Action |
|:--|:--|:--|:--|
| 1 | Section 5.2 is a placeholder; Discussion never engages the literature | Concede | **Author:** write 5.2 (brief ready; aim for about 600 words) |
| 2 | Slides overclaim (replacement, causal wording, "6.1-7.3 across all checks", 28 references, link review shown as done) | Concede | Fixed in the deck and script |
| 3 | Consolidation policy missing as a rival explanation | Concede | Added 1997 and 2019 notices to Section 2.2 with references |
| 4 | The 20 unmodeled events all have negative prior-year age | Concede | Disclosed in 3.3; all-55-event fits added (OR 7.64 and 6.70) |
| 5 | Firth over-predicts rare-event probabilities | Partly | FLIC reported (risks 6-7% lower); Puhr et al. (2017) cited |
| 6 | Linkage unvalidated; municipal mergers not discussed | Concede/partly | Mergers added to 5.4; worksheet ready; **human review still needed** |
| 7 | Generator size and capacity factor are mechanically coupled | Partly | Coupling stated in 4.3; decomposition framed with Ang (2004) |
| 8 | Start-year cohort equals age within a year | Concede | Stated in the abstract and 4.3 |
| 9 | No additive entry/exit decomposition | Partly | Melitz-Polanec decomposition added: 2.19 + 9.02 + 8.29 = 19.50 |
| 10 | "So what" and generic implications | Partly | Concrete monitoring use added to 5.3; "why it matters" slide added |
| 11 | Headline OR is the largest functional form; "predefined" undocumented | Partly | 4.2 now gives the full range (3.85-7.64) |
| 12 | Continuous operation untested as a confounder | Concede (upgraded) | Added: OR falls to 3.85 (1.89-8.76) but stays positive |
| 13 | Interpretation in Results; Figure 1 in the Introduction | Concede | Partly addressed earlier; Figure 1 kept in 1.1 as motivation |
| 14 | References: "(accessed ...)" form; Japanese titles | Partly | APA retrieval dates fixed; 5 new references; Japanese originals not added |
| 15 | Jargon ("support-rich", "witnessed entry", "attacks") | Concede | Replaced with plain terms |
| 16 | Figure 4C has no intervals; stale figure file name | Concede | Lineage-clustered 95% intervals added to every Figure 4C component (`output/component_intervals.csv`) |
| 17 | Viva readiness on advanced methods; code availability | Concede | Rehearsal answers added to the script; code deposit is the author's call |

## What changed in the conclusions

- RQ2 is now stated as a **scale and continuous-operation bundle**: the scale
  association roughly halves (6.72 to 3.85) once prior-year continuous
  operation is held fixed, but remains positive.
- RQ1's fleet-composition finding is now an exact decomposition rather than a
  qualitative contrast.

## Still open

1. Section 5.2: drafted by Claude at the author's request on 25 October; author reviewing.
2. Second-reviewer link check (people).
3. Word/PDF wording differences. Checked 23 October: the Word file (from
   `paper.md`) and the PDF (from `paper.tex`) share every number and claim and
   no number conflicts. The PDF is a condensed edit, about 1,350 words shorter
   overall; it leaves out the raw cohort medians (5.33-20.59 kW per t/day;
   0.145-0.475 MWh/t), the pathway audit counts, the output-bridge counts
   (47 and 51 of 55) and the full clerical-review paragraph. Submit the Word
   file (the Moodle template); if a PDF is needed, export it from Word rather
   than sending the LaTeX PDF.
4. Done 25 October: `08_verify_claims.py` recomputes the entry/exit split from
   the endpoint groups and requires the submitted thesis to report it. The
   entry-model numbers no longer appear in the thesis. Locally the check still
   fails only on the pre-existing `canonical_stage_hashes` item, so rerun it in
   the canonical environment before relying on the report.

## Supervisor decision, 25 October 2026: RQ2 cut

Prof. Han Ji advised dropping the first-entry question: modeling 35 events out
of 23,593 records costs a lot of work and adds little to RQ1 and RQ3. The
submitted thesis now asks two questions, RQ1 coverage and fleet composition
and RQ2 generator sizing (formerly RQ3), under the title "Coverage and
Generator Sizing". The cut is applied in the assignment build
(`apply_rq2_cut` in `code/publishing/25_build_assignment_thesis.py`); the
professor manuscript sources, the entry-model code and its outputs are kept
but not reported. Rows 4, 5, 11 and 12 above, and the continuous-operation
finding, no longer apply to the submitted thesis. Main text after the cut:
about 6,500 words by the strictest count, before Section 5.2.
