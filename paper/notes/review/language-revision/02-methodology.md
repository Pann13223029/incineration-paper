# Language Revision, Checkpoint 2: Methodology

Prepared 11 December 2026 for the author's review. Plan:
[language-revision-plan.md](../../planning/language-revision-plan.md).
The full old text is in git at commit `10d4ee8`
(`paper/manuscript/professor/paper.md`).

## Result

| Check | Result |
|:--|:--|
| Words in Section 3 | 1,417 (was 1,412) |
| Mean sentence length | 15.9 words (was 16.8); none over 35 words (was 1) |
| "rather than" | 0 (was 6) |
| Word and PDF sources say the same thing | Yes |
| Citations | Same 4 sources |
| Whole thesis main text | 7,870 words (was 7,865) |

The Methodology did not get shorter. About 100 words of repetition came out,
and two caveats came in, because the plan states each caveat once here and
once in Limitations. The Results and Discussion can now drop their copies.

**Numbers.** None changed and none was lost. "Thirty-six" is now written "36".

## Changes by subsection

| Section | Before | After | Why |
|:--|:--|:--|:--|
| 3.1 heading | "Source workbooks and recoverable provenance" | "Data source" | Plain |
| 3.1 | "the data-processing procedure reads the first workbook sheet and searches the first six spreadsheet rows for recognized Japanese header terms" | Moved to Appendix B.4, word for word in meaning | Implementation detail; the appendix already covers how workbooks are read |
| 3.1 | "Six rows are exact duplicates of another source record and are collapsed before identity resolution, leaving 23,593 unique facility-year records." | "Six rows exactly duplicate another row and are removed before linking, which leaves 23,593 records, each describing one facility in one fiscal year." | Defines "record" once; the term is then used throughout |
| 3.2 heading | "Stable administrative lineages and asset episodes" | "Linking records into stable administrative lineages" | Says what the section does |
| 3.2 | One 56-word sentence listing every step of the algorithm | Four short sentences | Readable |
| 3.2 | "not a claim that ownership, buildings, or equipment remain unchanged" | "It is an administrative link. It does not claim that the owner, buildings, or equipment stayed the same, and it is not a verified physical site." | The lineage caveat, stated once here |
| 3.2 | "Sixteen accepted links, spanning 14 lineages, have a low matching margin but strong evidence; the component analyses therefore include identity-certain sensitivities that exclude all 14 lineages." | "Sixteen links, in 14 lineages, were accepted on strong evidence but by a narrow margin. The RQ2 analysis is therefore repeated without those 14 lineages." | Plain |
| 3.2 | "the blinded clerical-review packet, whose independent completion remains outstanding" | "The linkage has not yet been validated independently: a blinded packet for a second reviewer has been prepared but not completed." | States the open point directly |
| 3.3 heading | "Analytical frames and estimands" | "Samples for each research question" | Plain |
| 3.3 | "Table 2 prevents their denominators from being blended." | Says which records each RQ uses, then: "All results are descriptive associations in administrative data. They do not estimate causal effects." | The causal caveat, stated once here |
| Table 2 | Title "Analytical frames after identity and data-quality checks"; columns "Frame, Facility-year rows, Stable lineages, Estimand"; rows "Full administrative panel", "Positive-throughput, positive-output generators", "Engineering-valid component model" | Title "Samples used in the analysis"; columns "Sample, Records, Lineages, Used for"; rows "All records", "Records with throughput and electricity output", "Records that pass the engineering checks" | Plain labels; the six numbers are unchanged |
| 3.4 | "Facility participation"; "four transparent percentages rather than asking readers to follow several similar formulas" | Four named measures: facility coverage, active-facility coverage, throughput coverage, design-capacity coverage | One word ("coverage") for one idea |
| 3.4 | "The annual percentages are repeated cross-sections, not direct conversion rates for continuing facilities." | "The annual percentages describe a different set of facilities each year, so a rise does not show that continuing facilities added generators." | Plain |
| 3.4 | "same-episode and complete-panel checks" | "lineages that stay in the same asset episode, and lineages observed in all 20 fiscal years" | Says what the two checks are |
| 3.5 heading | "RQ2: engineering decomposition and component models" | "RQ2: generator size, capacity factor, and utilization" | Uses the three fixed terms |
| 3.5.1 | "this thesis treats F as an administrative annual electrical capacity-factor proxy; later references to 'capacity factor' use this bounded meaning" | "The capacity factor F is calculated from annual reports instead of meter readings, so it is an approximate measure of how fully the generator was used." Also: "Generator design intensity D is called *generator size* in the rest of the thesis". | Plain; fixes the term |
| 3.5.1 | "The identity does not say that any one component is exogenous." | "The identity is arithmetic. It shows how the parts combine, but it does not show what causes what" | Plain |
| 3.5.2 | Start-year caveat was one clause; the age-and-cohort caveat was in the Results | "The start year is the year a facility reports as its start. It is not a verified date of generator installation. Within any fiscal year, start-year cohort and facility age carry the same information, so differences between cohorts combine the design standards of the time, aging, and survival." | The cohort caveat, stated once here |
| 3.5.3 heading | "Common-control accounting decomposition" | "Decomposition of cohort differences" | Plain |
| 3.5.3 | "This common-control identity decomposition is an accounting reconciliation of the relative log-scale components... it cannot independently confirm the outcome models or establish causal mediation." | "This holds exactly by construction, so the decomposition describes how a gap is made up. It cannot confirm the models or show that one part causes another." | Plain |
| 3.5.4 | A heading with one sentence | Merged into the end of 3.5.3 | A one-sentence subsection |

## Points for the author's judgement

1. **Table 2 labels.** The row and column labels changed (numbers did not).
   The Results still say "engineering-valid" in places; that will be aligned
   when the Results are rewritten.
2. **"Facility coverage" replaces "facility participation".** This follows the
   style sheet (one word for one idea). If "participation" is the term Prof.
   Han knows from earlier drafts, say so and it can stay.
3. **Technical words kept.** "Pooled ordinary-least-squares", "clustered by
   lineage", "reference cohort", and "decomposition" stay, because an examiner
   will look for them.
