# Final proofread (1 January 2027)

Four fresh readers checked the finished thesis: one for language and cross-references, one for numbers, one
for sources and one as an examiner. A separate tester tried to refute what each of them found.

## One wrong count, corrected

The count of places where a closed facility was followed by a large new one was too low. The code accepted a
new facility only if it first handled waste in its start year or the year after. The start year is a calendar
year and the records follow fiscal years (April to March). A facility that opens in January to March therefore
first appears one fiscal year before its start year, and the code left it out. Appendix B.4 did not state
this condition. The count of 175 large new or rebuilt facilities in the same appendix already treated these
openings correctly.

| Count | Before | Now |
|:--|--:|--:|
| Places with a closed and a new large facility | 56 | 76 |
| A new facility had a generator | 56 | 76 |
| A closed facility had a generator | 17 | 23 |
| No closed facility had one | 39 | 53 |
| Of these, another facility there already generated | 5 | 7 |
| A closed facility was also large | 51 | 71 |
| New facilities of 70 t/day or more: places, closed with, new with | 68, 18, 65 | 93, 25, 90 |
| New facilities below 70 t/day: places, closed with, new with | 21, 1, 0 | 26, 1, 2 |
| Size limit on the closed facility: places without a generator before, new with | 40, 37 | 58, 55 |

The conclusion is the same: 30% of the places had a generator at a closed facility under both counts, and all
of them had one at a new facility. The 20 added places are ordinary replacements, for example in Kobe, Saitama,
Shizuoka and Kusatsu. The author chose the corrected count on 1 January 2027. It appears in the Abstract,
Sections 1.1, 4.2, 5.4 and 6, Tables 7 and A.9, Appendix B.4, slide 12 and the script.

Earlier review notes still show the old count. They are kept as a record of what was known then.

## Conditions that the code used and the text did not print

Because of this error, four more readers rebuilt 89 counts from the printed rules alone, without seeing the code.
A second person explained each mismatch. No headline number was wrong. These conditions are now printed:

| Place | What was missing |
|:--|:--|
| Appendix B.4, the 76 places | The closed facility stopped before FY2024. Without this there would be 78 places, 24 with a generator at a closed facility. A rebuilt facility counts from its new start year |
| Appendix B.4, 19 of 4,512 | Cases in which the next record is reported as new are left out. Without this it is 19 of 4,531, still 0.4% |
| Appendix B.4, 175 first years | The first record at 100 t/day or more is used |
| Appendix B.4, extreme case | The authority of a facility that is gone comes from its FY2005 record |
| Section 4.2, 24 of 27 and 2 of 64 | Only facilities that handled waste in FY2024 |
| Section 4.4, 678 facilities | The start year never moved by three years or more between two records |
| Section 5.3, 145 large facilities | They handled waste in FY2024 |
| Appendix A.4 | The checks use the 6,511 records of the main comparison; which results are in logarithms; the regression behind the waste check; percentile ranks; the year pairs stay inside one asset episode; the eleven efficiency steps and 8.8 MJ/kg of the grant condition |
| Appendix B.4, 20 of 55 histories | A facility counts as new if it reported a generator no later than one year after its start year |
| Appendix B.5 | The heating values come from the records of Table 6 between 3 and 25 MJ/kg |

One test was wrong by a rounding error in the computer. One facility changed its generator size by exactly 5% and
was counted under "more than 5%". The text and the code now say "5% or more", so 47 and 34 stay.

Appendix B.3 says that one rule gives the Ministry's published number of facilities in every year from FY2015 to
FY2024. The text now names the source, Figure 9 of the Ministry's FY2024 report, and the code stops if the ten
numbers ever differ.

Three more readers then tested the new sentences, and a second person checked each point they raised. With the
printed rules and the owners' reports, every number in Appendix B.4 comes out as printed: 76, 23, 76, 53, 71 and 7;
58 and 55; 93, 25 and 90; 26, 1 and 2; 175 and 171; 19 of 4,512. So do the ten yearly counts of the Ministry and the
numbers of Appendices A.4 and B.5. Their confirmed wording points are included above. Table A.9 now says which 23 and
which 76 places it means.

## Five small language fixes

- Section 5.3: "these facilities" pointed to the wrong group.
- Section 5.4: "support the reading" had nothing to refer to. It is now "support the linking".
- Table 7: "9.0% lower" now says lower than what.
- Appendix A.4: a singular subject with a plural verb.
- Appendix B.6: "The audit" was never introduced.

## Checked without findings

- 117 cross-references, all correct.
- 53 references, each cited and each matching its citations.
- The efficiency steps of the grant condition, as read from the Ministry's manual in October 2026.
- About 320 numeric statements against the tables, the result files and, for the main ones, a recomputation.
- The Word file and the PDF have the same text, numbers, tables and figures.
- The examiner restated the answers to RQ1 and RQ2 correctly after one reading.

## Still open

- Approval of the title and the two questions by Prof. Han Ji.
- The author's own wording of the section on the use of AI.
- The title-page date, 11 December 2026, is before one retrieval date, 26 December 2026.
- The check of 51 record links by a second person. The thesis says that this was not carried out.
