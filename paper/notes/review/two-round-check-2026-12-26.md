# Two Rounds of Checks on the Revised Thesis, 26 December 2026

Ten checkers read the thesis in two rounds, and one more read the 23 paragraphs
changed after the second. All were AI agents working separately. Each disputed
fact was then checked again against the source, the code, or the result files
before the text was changed. No headline result changed.

| Round | Checkers | Findings |
|:--|:--|--:|
| 1 | Word file, first-time reader, citations, numbers, examiner, editor | 135 |
| 2, after the fixes | Changed passages, first-time reader, examiner, Word file | 29 |
| Last check, 23 changed paragraphs | One reader | 3 |

## Errors corrected

| Where | It said | It now says |
|:--|:--|:--|
| Section 1.1 | Two factors "almost doubled" electricity per tonne | Each accounts for about two-fifths of the rise. Together they give a ratio of 1.78, not 1.98 |
| Section 5.3 | Capacity of generating facilities +21%, their waste +4% | +19% and +3%, on all records, as in Section 4.4 |
| Section 5.3 | A generator came with a new facility "every time" | Limited to 100 t/day or more |
| Section 4.4, B.3 | Only the capacity-factor share depends on the first year | The utilization share does too (4.4% to 22.1%). The two together are steadier (16% to 22%) |
| Section 5.4 | Heating values are used only in Section 4.3 | In Sections 4.3 and 4.4 |
| Appendix A.3 | One lead for the 2000s cohort | Also the case where capacity factor is larger, and how close utilization comes in FY2005-FY2014 |
| Appendix B.3 | Variance ratios 0.016, 0.089, 0.426 (by asset episode) | 0.036, 0.106, 0.433 (by lineage) |
| Appendix B.3 | The second linkage does not use the official code | It uses the code within one coding period |
| Appendix B.3 | The second linkage gives 0.8 points because of its rule on rebuilding | Because it splits rebuilt facilities in two. The rule alone explains 0.4 of the 1.4 points |
| Section 5.2 | 75 incinerators rebuilt or being rebuilt (Kusube & Kawai, 2021) | Rebuilt or planned to be |
| References | Doami et al. with five authors; "Son & Matsui" | Six authors; "Le & Matsui" |
| Table C.1 | Morioka et al. cover 260 facilities | 293, of which 260 have FY2003 data |

## What was strengthened

- Section 2.6 states the contribution as three national measurements.
- Section 4.2 compares like with like at 100 t/day or more: all 39 places
  without a generator gained one with a new facility, against 13 of the 140
  facilities that kept running. None of the 129 that left the records ever
  reported a generator.
- Sections 4.2 and 5.4 say why the timing result does not depend on telling new
  sites from rebuilt ones, and that wrong links could still weaken it.
- The Abstract and the Conclusion now say that the links are not independently
  validated.

## Rules changed in `08_verify_claims.py`

Three wording rules looked for phrases the thesis no longer uses ("stable
administrative lineage", "all-record", "not modeled"). For the thesis they now
look for the current sentences with the same limits and numbers. The rules for
the journal manuscript are unchanged.

## Not applied

- The outline sentence in Section 1.2 stays, because a first-time reader uses it.
- The first sentence of the Conclusion stays.
- The web check of 69 facilities stays outside the thesis until the author has
  opened the links ([note](facility-web-check-2026-12-26.md)).

## Strongest objection to expect at the defense

"Your lineages break when a facility is rebuilt, so the small rise among
lineages observed in both years is partly produced by the linking. You also
compare new facilities with survivors chosen for having no generator."

1. The conclusion says "built or rebuilt". If every new lineage were a rebuilt
   site, the split would change (up to 9.9 of the 19.5 points), but the
   generator would still arrive with construction.
2. The comparison is like for like: 39 of 39 places against 13 of 140
   facilities, all of 100 t/day or more.
3. Survival does not explain the 13 of 140. None of the 129 large facilities
   that left had ever reported a generator, and in 51 of the 56 places the
   closed facility was also of 100 t/day or more.
