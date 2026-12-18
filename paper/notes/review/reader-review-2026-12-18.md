# Reader Review, 18 December 2026

Two independent "first-time outsider" readers read the built thesis PDF
(39 pages, built 11 December). Neither was told the intended takeaway.

- **Reader 1** read every page once, in order, logged each place they got
  lost, then retold the thesis from memory.
- **Reader 2** skimmed first (abstract, Introduction, headings, figures,
  tables, Conclusion), retold from the skim alone, then read the rest.

Both read the PDF's extracted text, not rendered pages. The two figures were
checked by eye separately. Claims marked "checked" below were confirmed
against `paper.md`, `paper.tex` or `output/`.

## Agreed goal

| Question | Answer |
|:--|:--|
| Reader | A first-time outsider from another field |
| Goal | Clear on one reading |
| Message to retell | The count hides the volume; turnover and generator size are support |
| Change allowed | Restructure if needed; analysis and numbers fixed |
| Scope | Thesis PDF; deck synced afterwards |
| Answer up front | A findings paragraph at the end of Section 1.1; Table 7 stays in 5.1 |
| Literature Review | Tighten from 1,790 to about 1,300 words; Table 1 to an appendix |
| Title | Add a finding-style main title (options below) |

## What the readers retold

Both retold the headline correctly and with the right numbers: about 41% of
facilities, about 80% of waste, about 70% of capacity. Both also retold the
19.5-point rise against 2.2 points among facilities in both years, and that
older facilities have smaller generators but do not run them less.

What did not survive:

- **Utilization.** Reader 1 forgot it is one of the three parts and could not
  explain why lower utilization raises MWh/t.
- **The reason it matters.** The skim found no implication. It is stated once,
  at the end of Section 5.2 (checked).
- **The cause.** The skim found no explanation for the turnover.
- **The unit of count.** Both said "facilities" where the thesis counts
  records and lineages. Neither could define "asset episode".
- **The secondary checks.** The 46.4% active-facility check, the 0.338 MWh/t
  figure, the gross-output model and the heating-value check left no trace.

## Findings, most serious first

1. **The answer arrives late.** The overall answer is clearest in Table 7, on
   page 18. The abstract leads with method and three sample counts before any
   finding, and carries about 14 numbers.
2. **Too many names for few things.** Record, facility, lineage, asset episode
   and incinerator alternate. So do generator size, design intensity and
   installed electrical capacity (2, 35 and 14 uses, checked), and gross
   intensity, gross MWh/t and generation per tonne (8, 14 and 2 uses).
3. **Numbers pile up after the main result (4.1).** 417, 408 and 410 records;
   41.1%, 40.4%, 46.4% and 46.6%; lineage groups of 732, 678, 713. Precision
   switches between one and two decimals, so 29.92% to 32.10% reads as 2.18
   points beside a stated 2.19 (checked; rounding).
4. **RQ2 is in log units.** Table 6 uses Greek headers and log points, and a
   part exceeds the whole (125%, 128%). The text never says that -1.565 and
   "79.1% lower" are the same number. In percent the total gaps are about 71%,
   50% and 24% lower (checked from Table 6).
5. **The capacity-factor result reads as a paradox.** The reader meets "35.3%
   higher" and Figure 2B before the explanation that a smaller generator runs
   closer to its rating. Two capacity-factor answers then appear (with and
   without utilization held fixed).
6. **The turnover finding has no heading.** It sits under the first finding's
   heading, and its best evidence (11% of leavers had a generator against 65%
   of arrivals) is in the last two rows of Table 3.
7. **The Literature Review delays the payoff.** Both readers would stop in
   2.3-2.5. It names methods not yet met and theory the thesis says it does
   not test. Unexplained terms: unit charging, MPaG, R1, frontier, lower
   heating value.
8. **Robustness is narrated in the main text.** Four near-identical triplets
   of gaps appear. Two different groups of "14 lineages" appear (lines 399 and
   544, checked), and -0.702 is the middle value of two different checks
   (checked).
9. **Results appear in the Discussion.** The 100 and 300 t/day shares in 5.2
   are new numbers (checked).
10. **Qualifiers interrupt the point.** In the main text "causal" appears 5
    times, "does not estimate" 4, "consistent with" 4 (checked). Fewer than
    Reader 1 felt, but the point of a paragraph often arrives as a negation.

Smaller defects (all checked):

- Figure 2's caption has gaps where marker symbols were dropped ("generator
  size , ... utilization .").
- Figure 2 Panel C's legend crowds the axis label.
- 35.3% appears three times with three meanings (lines 598, 673, 807). The two
  in the FY2005-only group are a coincidence: 207 of 586 lineages in each
  case, but different lineages (173 overlap).
- Table 3's "Lineages" column also holds record counts.
- Section 3.2 says codes are missing for FY2010-FY2012 but calls the gap
  "FY2009-FY2013" without saying why.
- The misreading guard ("this does not mean that 80.1% of waste becomes
  electricity") appears only in 5.1.

## What works and should be kept

- The first sentences of the abstract and the Conclusion.
- The Introduction's three-problems layout and its definitions of generator
  size, capacity factor and utilization.
- Figure 1 and its early position; Tables 2, 4 and 7.
- The two finding-style Results headings.
- The definition of a lineage together with what it does not claim.
- "That is the most that further expansion of generation could reach" (5.3).

## Reader suggestions not adopted

- **Cut the main text to 16-18 pages.** The APU minimum is 6,500 words; the
  plan lands near 7,000.
- **Move Table 7 into the Introduction.** Decided against; a findings
  paragraph does the job without putting results before the method.
- **Cite Table A.3's conversion ratio (6.6% to 19.6%) in the text.** The
  heating value's measurement basis is undocumented, so it stays a check.

## Plan

Each step edits `paper.md` and `paper.tex` together, then runs the text check.

| # | Step | Main changes |
|:--|:--|:--|
| 0 | Finish the citation fixes | The 20 sentence fixes and the Appendix A formula from the 11 December citation check. They touch sentences that later steps rewrite, so they go first. |
| 1 | Front door | New title. Abstract reordered: problem, 41/80/70, 19.5 against 2.2, one generator-size sentence, the implication, then method and caveat in one sentence each. Findings paragraph at the end of 1.1. Fold 1.2 into 1.1. Figure 1 caption ends with the takeaway and the guard. |
| 2 | One vocabulary | One name per idea. A short "terms and counts" box opens Section 3. One decimal for percentages in prose. Disambiguate the two groups of 14 lineages and the three 35.3% figures. |
| 3 | Results: two findings, two sections | Split 4.1 into "the count hides the volume" and "the rise came from turnover". Table 3 becomes one row per group (FY2005 share, FY2024 share, change). The 417/408/410 reconciliation moves to a table note. The size shares now in 5.2 move here. |
| 4 | RQ2 in plain units | Plain column heads and a percent row in Table 6. The "smaller generators run closer to their rating" explanation comes first. One worked facility through the identity. Figure 2 caption fixed, with a takeaway. Robustness becomes one sentence pointing to Table A.2. |
| 5 | Literature Review to about 1,300 words | Each subsection opens with its point. Table 1 moves to an appendix. Untested theory is cut. Unexplained terms are glossed or removed. |
| 6 | Discussion and Conclusion | The implication (decisions are made when a facility is built or rebuilt) leads 5.3 and enters the Conclusion with the 19.9% ceiling. Limitations reordered, largest first. Orphan paragraphs (0.338, gross-output model, rank persistence) move to Appendix B. |
| 7 | Rebuild and re-test | Build guards and the claims check updated for moved text. PDF rebuilt. Deck synced. A fresh reader repeats the retell test. |

Expected main text: about 7,000 words (now 7,527).

## Title options

1. *What the Facility Count Hides: Electricity Recovery at Japan's Municipal
   Incinerators, FY2005-FY2024*
2. *Four in Ten Facilities, Eight in Ten Tonnes: Electricity Recovery at
   Japan's Municipal Incinerators, FY2005-FY2024*
3. *Counting Facilities or Counting Waste? Coverage and Generator Size in
   Japan's Municipal Incinerator Fleet, FY2005-FY2024*

Current: *Coverage and Generator Sizing: Electricity Recovery in Japan's
Municipal Incinerator Fleet, FY2005-FY2024*.

## Outcome (18 December 2026)

Title 1 was adopted and steps 0 to 7 were carried out on branch
`thesis-submission-fixes`.

| Item | Before | After |
|:--|:--|:--|
| Title | Coverage and Generator Sizing | What the Facility Count Hides |
| Where the answer first appears | Table 7, page 18 | Abstract, then "What the thesis finds" in Section 1.1 |
| Main text | 7,527 words | 7,644 words |
| Literature Review | 1,790 words | 1,509 words (about 1,370 without the parenthetical citations) |
| Results | Two sections | Three, one per finding |
| Tables in the main text | 7 | 8: key terms (new), samples, FY2024 groups, groups of lineages (one row per group), cohort medians (new), capacity factor under three comparisons (new, added after the re-test below), decomposition (with percent), common readings |
| Moved to appendices | | Closest studies (Table C.1), cohort-by-year counts (Table A.4), the fleet figure of 0.338 MWh/t, the gross-output model, rank-persistence detail |

The main text is longer than the 7,000 words expected in the plan. The
findings paragraph, the key-terms table lead-in, the worked example, and the
capacity-factor explanation added more than the Literature Review gave back.

### Re-test with a fresh reader

One reader agent read the rebuilt PDF text once, without being told the
takeaway. It retold correctly, from memory: the headline with 41.1%, 80.1%,
and 70.5%; the 19.5 against 2.2 points and the turnover explanation; the role
of utilization; the 19.9% upper limit; the implication; and the main cautions.
It defined record, lineage, and asset episode correctly. All of these except
the headline were lost by the first two readers.

It still stumbled on capacity factor, which was told three ways within two
pages. That passage was then rewritten: Table 5 gained a utilization column,
the reconciliation moved before Table 6, and the sign reversal of the
utilization column moved from a table note into the text and the Figure 2
caption. This last rewrite has not been re-tested with another reader.

Other defects it found, all checked against the source and fixed:

- Heating value: "102 records lack it" did not account for the 603 records
  outside the plausible range.
- "Between 82% and 134%" could not be reproduced from the two-decimal cells
  of Table A.2, so the sentence now states only that generator size is the
  largest part of every gap.
- "The 2024 notice" was cited in the Discussion after its introduction had
  been cut from Section 2.2.
- Three pointers to appendices promised more than the appendix gives.
- Appendix A.1 used symbols without defining them, and the appendices still
  used older names for three terms.
- The roadmap did not mention Appendix C.

Suggestions not adopted: cutting Section 1.2 and the prose under Table 7 (both
answer APU criteria), and cutting the repeated status of the second-reviewer
packet (stated once in the Methodology and once in the Limitations by rule).

### Re-test of the capacity-factor passage

A second fresh reader (the first for this passage) read Sections 3.5 and 4.3 once. Verdict: "mostly". It
retold the main reason (smaller generators), the direction of utilization, the
sign reversal, and why a part can exceed 100% of the gap. Its arithmetic
checks on the tables all passed. It found one error and several rough spots:

- "The two roughly cancel" was true for the two oldest cohorts only. For
  2000-2009 the capacity factor is 9.0% lower when utilization is not held
  fixed, and its interval excludes zero.
- Three capacity-factor figures (medians, the model at equal utilization, the
  decomposition part) were never shown side by side in one unit.
- The worked example used 0.6 for both capacity factor and utilization.
- The utilization column of the decomposition table showed positive values
  beside prose saying utilization is lower.
- The Figure 2 caption did not say that Panel C differs from Panel B.

Changes made: a new Table 6 sets the three comparisons side by side in
percent; the decomposition table becomes Table 7 and the common-readings table
Table 8; the "roughly cancel" sentence is removed; the worked example uses
unequal values; the utilization column is headed "(sign reversed)"; the
Figure 2 caption states the difference between Panels B and C; the Abstract
and Introduction tie "not used less" to the adjustment. The R-squared sentence
and a repeated citation of Ang (2004) were cut from Section 4.3.

A third fresh reader then read the rewritten passage. Verdict: again
"mostly". It retold all three comparisons with their numbers, the 2000-2009
exception, the sign reversal, and the over-100% explanation, and every
arithmetic check passed. What it could not say was which comparison is the
thesis's answer, because the Abstract, Figure 2 and the Discussion each leaned
on a different one. Changes made in response:

- Section 4.3 now states the answer once: under both adjusted comparisons the
  two oldest cohorts' generators are not used less; the 2000s cohort's are
  used somewhat less unless utilization is held fixed; and in every cohort the
  capacity-factor difference is smaller than the generator-size difference.
- The Discussion, the common-readings table and the Conclusion attach "after
  the same adjustment" to their capacity-factor statements.
- The text gives intervals for the two oldest cohorts in the middle
  comparison and says why raw medians do not compare like with like.
- Panel B of Figure 2 is titled "Capacity factor at equal utilization", and
  the caption no longer derives Panel C from Panel B.
- Smaller fixes: the cohort is named beside 0.561; "(shown as +0.089)"; the
  1.20 upper bounds are explained in Section 3.5.1; Table 6 says its
  percentages come from unrounded estimates; four repeated sentences were cut.

Main text: 7,913 words.

A fourth fresh reader then read that version (commit `8abe51f`), including the
Discussion and Conclusion. Verdict: "yes". It found no real defect, retold the
capacity-factor answer and all three comparisons correctly, and confirmed that
the Abstract, Introduction, Figure 2 caption, Table 8, Discussion and
Conclusion match the answer stated in Section 4.3. All arithmetic checks
passed. The thesis text was not changed after this reading.

Polish it suggested, applied afterwards (not read by another fresh reader):

- Section 4.3 says the verdict for the two oldest cohorts is the same under
  both adjusted comparisons and only the size of the difference changes, and
  one sentence links lower utilization to the near-zero middle column.
- "The same electricity from half the tonnes" and its counterpart under
  Table 7 are marked as arithmetic.
- Table 6 prints the 95% intervals for both adjusted columns. Appendix A.1
  says where the decomposition's coefficients are, and Appendix A.3 says the
  two unprinted parts are smaller than the generator-size part in every row
  (27 of 27 rows in `output/review_cohort_gap_robustness.csv`).
- "Much smaller" generators becomes "23.5% to 79.1%" in the Figure 2 caption,
  Table 8, Section 5.1 and the Conclusion, and "not uniformly lower" becomes
  the plain statement (two oldest match, 2000s 9.0% lower).
- Figure 2: Panel A is titled "Generator size (installed capacity)", and the
  figure is now cited in the sentence just before it.
- Glosses: logarithms and the reference cohort in Section 3.5.2; "the maximum
  output it is built for" in place of "rated maximum".
- Cuts: the repeated "identity is arithmetic" caveat in Section 3.5.1 (it
  stays in Section 3.5.3 and the Limitations) and one robustness-check
  sentence that Appendix A.3 already covers.

Not applied: cutting "not a measure of efficiency or of net export" from
Section 3.5.1, because the caveat rule keeps it once in the Methodology; and
adding the middle comparison to Panel B of Figure 2, which Table 6 and
Panel C already show. Main text after the polish: 7,970 words.

A fifth fresh reader then read the polished version (commit `cd41e5c`).
Verdict: "mostly". All nine recall answers were graded correct, every
arithmetic and numbering check passed, and the other sections agreed with
Section 4.3. It withheld "yes" for one real defect outside the capacity-factor
passage: Section 4.3 said "the older cohorts shrink over the period", but
Appendix Table A.4 shows that only the pre-1990 cohort shrinks (66 records to
22); the 1990s cohort is flat and the 2000s cohort grows. The sentence now
names the pre-1990 cohort.

Small wording changes made with it: the answer sentence leads with the
verdict; "every older cohort"; the Figure 2 caption says "do not by themselves
show better operation"; the Introduction says use differences are "smaller
than the differences in generator size"; Appendix A.2 drops a leftover
sentence, names the third model, and notes that main-text percentages come
from unrounded coefficients. These changes have not been read by another
fresh reader. Main text: 7,971 words.
