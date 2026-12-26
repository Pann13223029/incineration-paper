# Plain-Language Rewrite of the Thesis, 26 December 2026

The author asked for a thesis that people without a mathematical background can follow, with simpler
research questions and the same contributions. Several AI agents argued over the structure and wording
before any text was written. Six fresh AI readers then tested the new text, each with a different task.
No headline result changed.

## The author's choices

| Choice | Decision |
|:--|:--|
| Research questions | Two plain questions |
| Mathematics | Words and percentages in Sections 1 to 6, with one worked example. Formulas and models in Appendix A |
| Terms | Everyday words. Each technical term appears once, in Table 1 |
| Length | About 7,500 words of main text (accepted: 7,300 to 7,800). Side checks move to the appendix |
| Main finding | Generators come with new or rebuilt large facilities. It opens the findings and closes the Conclusion |

## Research questions

| | Before | Now |
|:--|:--|:--|
| RQ1 | How did the share of facility records reporting a generator change from FY2005 to FY2024? How does that share compare with the share of waste handled by facilities that generate electricity, and with the share of processing capacity at facilities with a generator? How much of the change remains among lineages observed in both years? | How many of Japan's incinerators have a generator, and how much of the waste do they handle? Did the share with a generator grow mainly through existing facilities adding one, or through old facilities closing and new or rebuilt ones opening? |
| RQ2 | Among facility records with valid generation data, how do installed electrical capacity and annual capacity factor differ between start-year cohorts after adjusting for scale, technology, and year? Under the same adjustments, how much of each cohort's difference in gross MWh/t is accounted for by generator size, capacity factor, and utilization? | Among facilities that generate electricity, older ones produce less per tonne of waste than newer ones. Do they mainly have smaller generators for their size, or do they mainly use their generators less? |

The questions ask where a change or a difference lies. They avoid "why" and "because", since the records
show no causes. They say "share" and not "number", because the share is what the exact split divides.
The author approved this wording on 26 December 2026. The supervisor still has to approve it.

## Words

| Now | Before |
|:--|:--|
| Facility history | Lineage |
| Present in both years, gone from the records, new to the records | Continuing, disappearing, appearing lineage |
| Facility size | Processing capacity |
| Generator size | Installed electrical capacity per unit of processing capacity |
| Generator use | Capacity factor |
| How full the facility runs | Utilization |
| Start period | Start-year cohort |
| kWh | MWh |

## Errors found by the testers and corrected

| Where | Problem in the first draft | Correction |
|:--|:--|:--|
| Section 5.1 | The answer to RQ1 was stated the wrong way round | The set of facilities changed: 8.3 points from facilities that left, 9.0 from new or rebuilt ones |
| Sections 1.1, 4.3, 5.1 | The exception for 2000-2009 was missing | Stated each time: generator use may matter about equally for that group |
| Section 4.4 | The group of 678 facilities was described wrongly | Start year shifted by less than three years. Among them, 194 and 207 generated |
| Section 5.1 | Suggested that a larger generator would close the gap | Says that the thesis cannot show this |
| Appendix A.4 | One difference had the wrong sign | Direction corrected |
| Several citations | The scope of the cited study was wider than the source | Scope restored, for example 52 and 54 facilities in Yokoyama and Takaoka (2015) |

## Two more readers after the rewrite

One new reader read the finished text as a student from another field. A second compared all 28 slides and the
script with the thesis. Both found every headline number right.

| Where | Problem | Correction |
|:--|:--|:--|
| Sections 4.3 and 4.4 | One said that electricity per tonne hardly changes when a facility handles less waste. The other seemed to say that it rose because waste fell | Tested on the 173 facilities followed for 20 years with no reported rebuild. The rise is slow, at about 1% a year, and no larger where waste fell more. Sections 4.4 and 5.1 and Appendix A.4 now say so |
| Section 4.2, Table 3 | It was unclear where a rebuilt facility is counted | The note says that it is present in both years if its records could be linked, and otherwise one gone and one new |
| Section 4.3 | The median change in generator size is zero, but the spread was only in the appendix | The text adds that it changed by more than 5% at 47 of 173 |
| Section 5.1 | "Nearly half" for 8.3 of 19.5 points | "More than two-fifths" |
| Section 5.3 | "Mostly as hot water on site" had no figure | 284 of the 293 facilities, now counted by the analysis (Appendix B.3) |
| Sections 1.2, 4.4, 5.3 and 6 | Four sentences sounded like a forecast, a cause, or proven closures | Reworded |
| Slides and script | 23 points: conditions left out, three claims that were too strong, and "count" where "share" was meant | Corrected, except the two technical terms on slide 13, which are explained there on purpose |

Three more readers then checked only these last edits, and a separate reader tried to refute each of their
26 findings. Five were refuted. The other 21, at 18 places, were wording problems and are corrected, for example a comparison
without its second half in Section 4.2, and the 17% rise in Section 5.1, which holds only for facilities that were
probably not rebuilt. No number was wrong.

## Checks

- Two new claim checks were added. One compares every row of Tables 3, A.1, A.4, A.6, A.8, B.1 and B.2 with
  the result files. The other counts how often each headline number must appear, so that one copy cannot
  drift from the others.
- The Markdown and LaTeX sources carry the same text, and no sentence is longer than 35 words.
- The progress slides and the script use the same words, figures and table numbers as the thesis.

- `npm run analysis:rebuild` reproduced every result file. `claims:verify`, `paper:check`, `repo:check` and the
  independent recount (553 of 553 values) pass.
- Main text: 7,787 words (before: 9,350). Abstract: 248 words. Average sentence: about 15 words.

## Still open

- Approval of the title and the reworded questions by Prof. Han Ji.
- The author's own wording of the section on the use of AI.
- The check of 51 record links by a second person.
- The sources listed in `firecrawl-queue-2026-12-26.md`.
