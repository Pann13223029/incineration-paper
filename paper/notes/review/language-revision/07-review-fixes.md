# Review Fixes After the Language Revision

Prepared 11 December 2026 for the author's review. These changes follow a
full read of the thesis by two readers, one of them with no knowledge of the
earlier edits. The old text is in git at commit `fc4df57`.

The first round of fixes re-ran no analysis. Every new number in it comes from an existing output file
(`output/cohort_year_overlap.csv`, `output/fy2024_fleet_segments.csv`,
`output/fleet_turnover_decomposition.md`) or from arithmetic on a table
already in the thesis.

## Result of the text fixes (before the three analyses further down)

| Check | Before | Now |
|:--|:--|:--|
| Main text | 7,507 words | 7,855 words |
| Sentences over 35 words | 0 | 0 |
| Word and PDF sources | same | same |
| Main-text tables | 5 | 7 |
| Sources cited | 42 | 42, none uncited |
| PDF length | 37 pages | 38 pages |

The text grew because the fixes add evidence. The Literature Review is 36
words shorter.

## Two errors in the PDF, now fixed

The PDF printed literal asterisks around two terms, `*stable administrative
lineage*` (Section 3.2) and `*Throughput coverage*` (Section 3.4). Both came
from the language revision and are now italic, as in the Word file. The text
checker missed them because it compared the two sources after stripping
emphasis on one line only; it now handles emphasis that wraps across lines.

## New tables (later tables are renumbered)

| Table | Content | Why |
|:--|:--|:--|
| Table 4 (new, Section 4.1) | The 1,014 FY2024 records in four groups that do not overlap: 410, 469, 9, 126 | The old prose gave 410 + 469 + 126 = 1,005 and left the reader to find the other 9 |
| Table 5 (new, Section 4.2) | RQ2 records by start-year cohort in FY2005, 2010, 2015, 2020, 2024 and in all years | Cohort sizes appeared nowhere; the pre-1990 cohort falls from 66 to 22 and the 2010-or-later cohort grows from 7 to 156 |
| Table 3 | Two rows added for the 713 lineages observed in all 20 years | The text said "Table 3 reports every group" but this group was missing |
| Table 6 | Was Table 4 (decomposition) | Renumbered |
| Table 7 | Was Table 5 (common readings) | Renumbered |

## Changes to the argument

| Where | Before | After |
|:--|:--|:--|
| Table 7, row 3 | "Newer cohorts are simply more efficient." | "Newer cohorts produce more per tonne because they are operated better." The conclusion now says the gap lies in what is installed, and that the data cannot separate a larger generator from higher design efficiency. |
| 5.1, RQ2 | Ended at "not ... a single score of operating efficiency" | Adds that the evidence separates design from operation and does not show newer facilities are no more efficient |
| 4.1 | "little conversion among continuing lineages" | States that 10 of the 16 generators added on net are in the 54 lineages that changed asset episode (12 to 22) |
| 5.1, RQ1 | "a changing fleet more than conversion" | Adds: consistent with generators arriving with new or rebuilt facilities and rarely being added to existing equipment |
| 4.2, after Table 6 | "Generator size is the largest part" | Adds that it is 125% and 128% of the two oldest cohorts' gaps and 98% for the 2000s, and that lower utilization in older cohorts offsets part of the gap |
| 4.2, last paragraph | Persistence reported without a conclusion | Adds that the generator-size gap is therefore unlikely to reflect aging, but can reflect survival (Table 5) |
| 5.4 | Lineage limits | Adds that a facility rebuilt under a new name or start year may be linked as a new lineage |

## Inconsistencies fixed

| Where | Problem | Fix |
|:--|:--|:--|
| 5.4 | "Too few records report heating value" contradicted 5,806 of 6,511 with a plausible value | States the count and the real reason: units and measurement basis are not verified across years |
| 3.2, 3.5.3 | Two different sets of 14 lineages read as one | 3.2 says six of the 14 narrow-margin lineages are in the RQ2 sample; 3.5.3 says the cohort-change set is a different 14 |
| 3.4 | "four percentages" against three measures elsewhere | "three coverage measures and one check" |
| 5.2 | "100 t/day or more" against "300 t/day or more" in 5.3 | "300 t/day or more, with 100 t/day as the minimum" |
| Appendix A.2 | Table 6 and A.1 said to serve "both research questions" | "RQ2" |
| Appendix B.1 | "35 links around reported first generation" against 55 events in Section 1.1 | "the links around 35 of the 55 first-generation events" |

## Wording

- Softened: "the most direct explanation" is "a plausible explanation";
  "finds the national pattern behind that result" is "a national pattern
  consistent with that result"; "effectively set for its working life" is
  "changes little from one year to the next"; "readiness for decarbonization"
  is removed; "the volume any further expansion ... would address" is "the
  most that further expansion ... could reach, not an estimate of what is
  feasible".
- "two margins" is "two parts" (Introduction and Conclusion).
- Section 1.1 says the linking objective is a precondition for both questions.
- Section 2.2: the unit-charging and Fukushima/FIT paragraphs are shorter, the
  2024 consolidation notice is introduced here, and the last paragraph states
  an expectation instead of a conclusion.
- Section 2.5 introduces index decomposition (Ang, 2004) before it is used.
- Section 2.6 states the two questions the thesis connects; the findings it
  used to preview are left to Sections 4 and 5.
- Section 3.5.3 defines rank persistence.
- Section 4.2: "The gross-output model agrees" now says what the model does;
  the elasticity of 0.532 is interpreted (larger facilities carry
  proportionally larger generators).
- Two "therefore"s with nothing to follow from are removed (4.1, Conclusion).
- Appendix B uses "generator size", "records", and "narrow-margin link", and no
  longer refers to an earlier draft's interpretation.

## Figure 2

Redrawn with the thesis's labels: "Generator size", "Utilization",
"Total gap", and the panel title "C. Parts of the gap in log gross MWh/t".
The caption no longer has to translate the labels. The estimates are unchanged.

## Deck and script

Table numbers updated (decomposition is Table 6, common readings Table 7) and
the main-text length is "about 8,100 words".

## Three new analyses (added after the fixes above)

Script: `code/analysis/10_review_sensitivities.py`. Report:
`output/review_sensitivities.md`. No existing stage, sample, or estimate was
changed, and the script reproduces the thesis's primary gaps (-1.250, -0.690,
-0.272) and the counts in Table 3 before adding anything. The thesis build now
fails if these numbers drift from the output files.

| Analysis | Result | Where it is in the thesis |
|:--|:--|:--|
| Cohort gaps under each robustness check | Generator size is the largest part in all nine rows, between 82% and 134% of each total gap. Keeping only the 401 lineages still in the sample in FY2024 gives -1.21, -0.70, -0.27, almost the primary result. The gaps are smaller in FY2005-FY2014 (-1.07, -0.51, -0.14), when the reference cohort has only 102 records. | Appendix Table A.2; two sentences in Section 4.2; Appendix B.3 points to it |
| Size of each group of lineages | Median processing capacity is 50.5 t/day for lineages seen only in FY2005 and 128 t/day for those seen only in FY2024. Full continuous operation: 35.3% against 80.9%. At 100 t/day or more: 35.3% against 61.9%. Across all records the share at 300 t/day or more barely moves (15.3% to 18.3%). | New "Median t/day" column in Table 3; one sentence in Section 4.1; three in Section 5.2 |
| Heating-value check | On the 5,806 records with a plausible heating value, heating value explains -0.050, +0.003, and -0.015 of gaps of -1.252, -0.702, and -0.267. Median heating value is 8.3 to 8.6 MJ/kg in every cohort. Dropping FY2005-FY2006 changes nothing by 0.01. | Appendix Table A.3; one paragraph in Section 4.2; one sentence in Sections 3.5.3 and 5.4 |

What the results change in the argument:

- The survival concern now has evidence against it for the study period. It
  still cannot cover facilities that left the records before FY2005, and the
  text says so.
- The consolidation reading in Section 5.2 is better supported, with one
  qualification the data add: the fleet has moved toward the 100 t/day minimum
  more than toward the 300 t/day target.
- Section 5.4 no longer says the thesis builds no thermal measure. It says the
  heating value is used only for this check and no thermal efficiency is
  reported.
- The gross thermal conversion ratio (6.6% for the oldest cohort, 19.6% for
  the newest) is in Table A.3 with a statement that it is not a verified plant
  efficiency. It is not quoted in the main text.

Length: the main text is now 8,123 words (it was 7,855), and the PDF is 41
pages. The loose target was about 7,000 words, so the author may want to cut.
The Literature Review (2,092 words) is the easiest place.

Not checked: whether the processing code's kcal/kg conversion was actually
applied in FY2005 and FY2006. The text says it "may" be, and the check drops
those years either way.

## Still not done (each needs a new analysis or a fact from the author)

1. A decomposition of the rise in throughput coverage.
2. How exactly the Ministry's 415 of 991 differs from 417 of 1,014.
3. Whether the 35 reviewed first-generation events are the ones with a
   reported facility age.
4. A source for "a smaller generator runs closer to its rating".
