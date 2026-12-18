# Accuracy audit of the thesis numbers, calculations and formulas

Date: 2026-12-18. Thesis version audited: commit `1482d23`
(`paper/submission/graduation-research-ii/assignment-thesis.pdf`).

## Result

No wrong number was found. Every value checked matches the thesis to the last
printed digit. Three places described a number slightly loosely; they are
listed under "Wording findings" and were reworded afterwards (see "Fixes").

## What was checked

1. **The pipeline reproduces.** `code/analysis/07_rebuild_analysis.py` was run
   from the 20 raw Ministry workbooks. All 69 data and result files in
   `data/processed` and `output` came out byte-for-byte identical, apart from
   the regenerated verification report and two exploration figures that the
   thesis does not use. The unit tests pass (10 of 10).
2. **An independent recomputation agrees.**
   `code/review/34_independent_recompute.py` rebuilds every ratio, sample and
   model from the raw panel columns with its own code. It imports nothing from
   `code/analysis`: the regressions use plain least squares and a hand-written
   lineage-clustered covariance. It compares 226 values with the thesis and
   all 226 match:

   | Block | Values |
   |:--|--:|
   | Panel and linkage counts (Section 3.3) | 10 |
   | Coverage and the FY2024 groups (Section 4.1, Table 3) | 22 |
   | Endpoint groups and the coverage split (Section 4.2, Table 4) | 35 |
   | RQ2 sample, identity and medians (Tables 5 and A.4) | 57 |
   | Models and decomposition (Tables 6, 7 and A.1) | 75 |
   | Robustness, thermal check, persistence, fleet figure | 18 |
   | FY2005 and FY2024 workbooks read directly, without the parser | 9 |

   Run it with `npm run review:recompute` (add `-- --verbose` to list every
   value).
3. **The formulas match the code.** Equations (1) to (5) in Section 3.5.1 and
   the formulas in Appendix A.1 were compared with the lines that implement
   them and read in the typeset PDF (pages 11, 30 and 31).
   - `D = K/C`, `F = G/(8.76 K)`, `U = W/(365 C)` and `Y = G/W` are computed
     exactly as written. The identity `Y = 0.024 D F / U` holds in every one of
     the 6,511 records (largest error below 1e-9), and 8.76/365 is exactly
     0.024. The worked example gives 0.4032, printed as 0.403.
   - The two models use the variables Appendix A.1 lists. The omitted
     categories are the ones Appendix A.2 names.
   - The decomposition parts add up to the total gap exactly in each cohort,
     and the three parts of the coverage split add up to the 19.50-point
     change exactly.
   - Percentages are `100 (exp(b) - 1)` of the unrounded coefficients, and the
     intervals are the coefficient plus or minus 1.96 clustered standard
     errors, converted the same way.

## Wording findings (numbers correct, description loose)

1. **Size shares and medians leave out records with no reported capacity.**
   In FY2024, 5 of the 1,014 records report no processing capacity (one of
   them in the FY2024-only group). The thesis values (56.9% and 18.3% at
   100 and 300 t/day or more, 61.9% and a median of 128 t/day in the
   FY2024-only group) are taken over the records that report a capacity. Over
   all records they would be 56.6%, 18.2%, 61.7% and 127.5. Section 4.2 says
   "across all records" without this qualification.
2. **The fleet figure is not quite "the RQ2 sample".** Appendix B.3 says the
   records that pass the engineering checks cover 79.7% of FY2024 throughput.
   That figure uses 404 records. The RQ2 sample keeps 401 of them (79.5% of
   throughput), because it also drops three facilities whose reported start
   year (2025) is after the fiscal year. The other two numbers in the
   sentence (0.425 and 0.338) are the same either way.
3. **One formula in Appendix A.1 omits an indicator.** The share of active
   records with output is computed over records with both output and
   throughput, but the formula's numerator shows only the output indicator.
   The two agree in FY2005 and FY2024, the years the thesis reports; they
   differ by one to three records in seven other years.

## Fixes

Applied after the audit, on the author's instruction. No number changed.

1. The note under Table 4 now says that median t/day and the size shares use
   the records that report a processing capacity (all 1,318 in FY2005 and
   1,009 of 1,014 in FY2024). Section 4.2 says "among the records that report
   a processing capacity" in place of "across all records".
2. Appendix B.3 now describes the 404 records behind the fleet figure by their
   own rule, and adds that the RQ2 sample keeps 401 of them because the other
   three report a start year after FY2024. Appendix A.1 points to that
   description.
3. The formula for the share of active records with output now carries the
   throughput indicator in its numerator.

Main text after the fixes: 8,005 words. The text check, claims check, layout
check and thesis build pass, and the three changed pages were read in the PDF.

## The stage-hash failure

Before the audit, `08_verify_claims.py` reported a code-hash mismatch for
every stage. The cause was benign: each stage manifest stores the hash of
every script in `code/analysis`, including the checker itself and the two
sensitivity scripts (`09`, `10`), which no pipeline stage imports. Editing the
checker therefore marked every stage as stale. No stage script had changed,
and the rebuild confirmed that no output had either. The manifests were
regenerated by the rebuild. The check will fail the same way after any later
edit to the checker until the rebuild is run again.

## New guards

`08_verify_claims.py` now also checks five things in the thesis against the
result files and the regression sample: the six capacity-factor cells of
Table 6 with their intervals, the "23.5% to 79.1%" range, the Table 5 rows
(records and four medians per cohort), the heating-value counts (102 and
603), and the statement that generator size is the largest part in all 27
robustness rows. Each guard was tested by altering its number in a copy of
the text and confirming that only that guard failed.
