# Review of the Three Added Analyses, 25 December 2026

Three analyses were added to the thesis at the author's request. Script:
`code/analysis/11_link_and_turnover_checks.py`. Every number is guarded in
`08_verify_claims.py` and recomputed separately in
`code/review/34_independent_recompute.py`.

| Analysis | Where | Result |
|:--|:--|:--|
| National split that joins RQ1 and RQ2 | 3.6, 4.4, Table 9, A.1, B.3 | Gross MWh per tonne of all waste rose from 0.171 to 0.338; coverage 43.1% and generator size 41.3% of the rise |
| Start-year evidence on the turnover | 3.4, 4.2 | 234 of 282 appearing lineages report a start year of 2005 or later |
| Where the waste without generation goes | 4.2, Table 5 | 145 facilities of 100 t/day or more started before 2000 handle 57.5% of it |

## How they were tested

- A first-time reader read the thesis once and retold it. The headline and all
  three additions came back correctly.
- A skeptical examiner recomputed the analyses from the panel. The arithmetic
  held. Several readings did not, and were changed.
- A second reader, new to the thesis, read only the changed sections. They
  retold them correctly, including why utilization fell and why the missed
  links matter little. Eight wording fixes followed, among them: definitions
  under Table 9, the 45% share of the lineages observed in both years, and 53%
  and 22% in the Abstract.

## Findings and what was done

| Finding | Checked | Change |
|:--|:--|:--|
| Lower utilization was called arithmetic ("fewer tonnes"). Tonnes at generating facilities rose 4%; their processing capacity rose 21% | Yes | Sentence replaced; the ratio of 1.71 removed |
| "What is built, not how it is run" was not shown for the national split | Yes | Split by lineage group added: 67% of the coverage rise, 70% of the generator-size rise and 55% of the total come from appearing and disappearing records |
| Facilities in both years also rose, from 0.202 to 0.277 | Yes | Reported, with the reason: waste down 24%, generation up 5% |
| "Smaller facilities rarely generate" hid a break at 70 t/day | Yes | 24 of 27 at 70-99 t/day and 2 of 64 below now reported |
| "Fuller use did not contribute" depends on the first year | Yes | Now "contributed little"; three-year averages and other start years in B.3 |
| "Not an artifact of linking" was too strong: 33 of the other 48 appearing lineages look like missed links | Yes, with a second search | Wording removed; reported in 4.2, 5.4 and B.3 with the rejoined split (2.35, 9.23, 7.92 points) |
| "Older, larger facilities": 111 of the 145 are below 200 t/day | Yes | Stated in 4.2 |
| Baseline of 12.9% included the disappearing lineages | Yes | Baseline is now lineages in both years, 8.9% |
| Stable ranks alone do not rule out aging | Yes | Added that installed capacity is a rated figure |
| "The most that expansion of generation could reach" | Yes | Now "wider coverage" |

Not changed: "not used less" for the two oldest cohorts. The intervals (-6.9%
to +10.8% and -5.0% to +9.6%) are printed in Table 7.

## Open

- The 33 possible missed links are not used in the main results. If the second
  reviewer confirms them, the linkage rules need a new pass and every
  lineage-based number would move slightly.
- The blinded review of the 51 riskiest links is still not done.
