# Language Revision, Checkpoint 6: Conclusion, Abstract, and Final Pass

Prepared 11 December 2026 for the author's review. Plan:
[language-revision-plan.md](../../planning/language-revision-plan.md).
The full old text is in git at commit `cbc4e47`
(`paper/manuscript/professor/paper.md`).

## Result for the whole thesis

| Check | Before the revision | Now |
|:--|:--|:--|
| Main text, Introduction to Conclusion | 7,808 words | 7,507 words |
| Sentences over 35 words | 36 | 0 |
| Places where the Word and PDF sources differed | about 22 paragraphs | 0 |
| "rather than" in the Abstract and main text | 23 | 0 |
| "plant" in the Abstract and main text | 41 | 0 ("facility") |
| British spellings | 4 words | 0 |
| Sources cited | 42 | 42, none uncited |
| PDF length | 39 pages | 37 pages |

| Section | Before | Now |
|:--|--:|--:|
| Abstract (not in the main-text count) | 200 | 232 |
| 1. Introduction | 859 | 866 |
| 2. Literature Review | 2,400 | 2,128 |
| 3. Methodology | 1,357 | 1,434 |
| 4. Results | 1,340 | 1,256 |
| 5. Discussion | 1,680 | 1,613 |
| 6. Conclusion | 172 | 210 |

## Abstract

| Before | After | Why |
|:--|:--|:--|
| "Facility counts can misdiagnose electricity recovery when they collapse fleet coverage and engineering performance into one statistic." | "The share of incineration facilities that generate electricity is widely quoted, but a count of facilities does not show how much waste they handle or why their output differs." | Says the problem in plain words |
| "This thesis deterministically links 23,593 Japanese municipal-incinerator records..." | "This thesis uses a deterministic procedure to link 23,593 records of Japanese municipal incinerators..." | Plain |
| "positive-output facilities handled 80.1%... installed-capacity facilities represented 70.5%" | "facilities that generated electricity handled 80.1% of recorded waste, and facilities with a generator held 70.5% of processing design capacity" | The thesis's terms |
| One 60-word sentence joining the 19.5-point rise, the 2.2 points, and the decomposition with a semicolon | Two sentences | Readable |
| "Among 6,511 engineering-valid generator-years... while annual capacity-factor proxies were not uniformly lower; these cohort gaps combine design vintage, ageing, and survival." | "Among the 6,511 records that pass engineering checks... Capacity factors were not uniformly lower, and generator size was the largest part of each older cohort's gap in gross generation per tonne. These cohort differences combine design standards, aging, and survival." | The thesis's terms; American spelling |
| "The contribution is a two-margin national diagnosis of coverage and generator sizing; it does not identify physical projects or causal effects." | "The contribution is a national diagnosis of coverage and generator sizing. The results are descriptive and do not identify physical projects or causal effects." | Two sentences |

The Abstract is 232 words (was 200), under the 250 set in the plan. It grew
because the long sentences were split and the first sentence now states the
problem. All 15 numbers are unchanged. The keywords are unchanged.

## Conclusion

| Before | After | Why |
|:--|:--|:--|
| "Japan's municipal-incineration fleet looks different at two margins." | "Japan's municipal incineration fleet looks different depending on what is measured." | Plain |
| One 62-word sentence with a semicolon | Two sentences | Readable |
| "the 19.50-point all-record rise since FY2005 is only 2.19 points among endpoint-common lineages, consistent with a substantial fleet-composition contribution" | "Facility coverage rose by 19.5 points from FY2005, but by only 2.2 points among lineages observed in both years, which is consistent with a change in the composition of the recorded fleet." | Plain; one decimal, as in the Abstract |
| "sizing is the largest accounting component of their gross-intensity gaps" | "Generator size is therefore the largest part of their gaps in gross MWh/t." | The thesis's terms |
| One 67-word sentence listing four directions for future research | Three sentences | Readable |

The Conclusion is 210 words (was 172) for the same reason.

## Numbers: one rounding change, as the plan's style sheet set out

The style sheet reports point changes to two decimals in Section 4.1 and
Table 3 and to one decimal elsewhere. Three places still had two decimals and
now match the Abstract:

| Place | Before | After |
|:--|:--|:--|
| Table 5, row 2 | "19.50-point rise"; "2.19 points" | "19.5-point rise"; "2.2 points" |
| Section 5.1, RQ1 | "19.50 percentage points"; "2.19 points" | "19.5 percentage points"; "2.2 points" |
| Conclusion | "19.50-point"; "2.19 points" | "19.5 points"; "2.2 points" |

Section 4.1 and Table 3 keep 19.50 and 2.19, with the 9.02 and 8.29 that add
up to them. No other number in the thesis changed during the revision.

## Final consistency pass

- **Introduction.** "the endpoint comparison in Section 4.1" is now "the
  comparison of the first and last years in Section 4.1".
- **Appendices** (terms only, no rewrite; 13 small replacements in each
  source): "lineage resolver" is "linking procedure"; "generator-years" is
  "records"; "estimands" is "results"; "identity-certain sensitivities" is
  "sensitivity analyses"; "sizing" is "generator size"; "engineering-valid
  rows" is "rows that pass the engineering checks"; "positive-output
  participation" is "facility coverage ... by electricity output".
- **A sweep of the main text** finds none of the retired terms: plant,
  positive-output, engineering-valid, endpoint, prevalence, participation,
  estimand, vintage, resolver.

## Progress deck and script

Updated afterwards, at the author's request, to use the thesis's terms. No
number and no finding changed.

- "plant" is "facility" throughout; "facility histories" is "lineages", with
  a one-line gloss on slide 6.
- "Size, Use, Loading" is "Generator size, Capacity factor, Utilization" on
  slides 10, 13 and 27 and in the script.
- The exact split is worded as in the thesis: continuing lineages, records
  that appear, records that disappear (slides 2, 10, 12, 26).
- Tables 1 to 5 carry the thesis's titles; slide 26 uses Table 3's row labels.
- "accounting" is "arithmetic" or "exact identity"; "endpoint" is "first and
  last years"; "ageing" is "aging".
- The progress slide now shows 7 of 9 done: Section 5.2 is written and the
  language revision is finished; the main text is "about 7,500 words". The
  deck stays dated October 2026.

## Still for the author

1. **AI-use declaration.** Unchanged, as agreed. It should now say that AI
   tools redrafted the language of the whole thesis, and that Section 5.2 and
   parts of the Literature Review were drafted with AI help. The opening words
   "During the preparation of this thesis, the author used" must stay, because
   the build checks for them.
2. **Second-reviewer link check.** Still open; the thesis says so in Sections
   3.2 and 5.4.
3. **Figure 2.** The image still prints "Generator design", "Waste loading",
   and "Common-control component accounting". The caption explains the labels.
4. **Length.** 7,507 words, against a loose target of 7,000 and a minimum of
   6,500. Going lower means cutting content, not wording.
5. **Read the whole thesis once in the PDF.** Each section was reviewed from a
   list of changes; the argument has not been read end to end by its author
   since the rewrite.
