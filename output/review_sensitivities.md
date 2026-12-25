# Review Sensitivity Checks (December 2026)

All gaps are log differences from the 2010-or-later cohort under the shared control
design (processing capacity, number of furnaces, technology, fiscal year), with
standard errors clustered by lineage. These are descriptive, not causal.

## 1. Cohort gaps in log gross MWh/t under each check

Each cell is the total gap, with the generator-size part in parentheses.

| Check | Records | Lineages | Before 1990 | 1990-1999 | 2000-2009 |
|:--|--:|--:|:--|:--|:--|
| Primary sample | 6,511 | 493 | -1.25 (-1.56) | -0.69 (-0.88) | -0.27 (-0.27) |
| FY2005-FY2014 only | 2,882 | 356 | -1.07 (-1.35) | -0.51 (-0.69) | -0.14 (-0.11) |
| FY2015-FY2024 only | 3,629 | 444 | -1.31 (-1.64) | -0.74 (-0.93) | -0.29 (-0.29) |
| Each lineage weighted equally | 6,511 | 493 | -1.41 (-1.74) | -0.80 (-0.97) | -0.33 (-0.33) |
| Without lineages that have a narrow-margin link | 6,450 | 487 | -1.25 (-1.57) | -0.69 (-0.88) | -0.27 (-0.27) |
| Without lineages whose cohort changes | 6,291 | 479 | -1.31 (-1.62) | -0.70 (-0.88) | -0.28 (-0.27) |
| Only lineages still in the sample in FY2024 | 5,642 | 401 | -1.21 (-1.49) | -0.70 (-0.91) | -0.27 (-0.27) |
| Without start-year records | 6,330 | 476 | -1.27 (-1.56) | -0.71 (-0.88) | -0.29 (-0.26) |
| Conservative engineering bounds | 6,432 | 490 | -1.23 (-1.55) | -0.68 (-0.87) | -0.28 (-0.27) |
| Broad engineering bounds | 6,535 | 496 | -1.25 (-1.57) | -0.69 (-0.89) | -0.27 (-0.27) |

Generator-size part as a percentage of the total gap:

| Check | Before 1990 | 1990-1999 | 2000-2009 | Reference-cohort records |
|:--|--:|--:|--:|--:|
| Primary sample | 125% | 128% | 98% | 1,148 |
| FY2005-FY2014 only | 126% | 134% | 82% | 102 |
| FY2015-FY2024 only | 125% | 126% | 99% | 1,046 |
| Each lineage weighted equally | 124% | 121% | 98% | 1,148 |
| Without lineages that have a narrow-margin link | 126% | 128% | 99% | 1,124 |
| Without lineages whose cohort changes | 124% | 126% | 97% | 1,097 |
| Only lineages still in the sample in FY2024 | 123% | 130% | 101% | 1,137 |
| Without start-year records | 123% | 124% | 91% | 1,000 |
| Conservative engineering bounds | 126% | 128% | 96% | 1,111 |
| Broad engineering bounds | 126% | 128% | 100% | 1,155 |

## 2. Processing capacity of each group of lineages in FY2005 and FY2024

| Group | FY | Lineages | Median t/day | 100 t/day or more | 300 t/day or more | Total t/day | With a generator |
|:--|--:|--:|--:|--:|--:|--:|--:|
| All records | 2005 | 1,318 | 80 | 44.5% | 15.3% | 189,458 | 285 |
| All records | 2024 | 1,014 | 120 | 56.9% | 18.3% | 176,969 | 417 |
| Lineages in both years | 2005 | 732 | 100 | 51.9% | 18.6% | 123,256 | 219 |
| Lineages in both years | 2024 | 732 | 120 | 54.9% | 18.7% | 126,990 | 235 |
| In both years, same asset episode | 2005 | 678 | 100 | 51.9% | 17.8% | 111,469 | 207 |
| In both years, same asset episode | 2024 | 678 | 120 | 55.3% | 18.0% | 115,134 | 213 |
| Lineages in all 20 fiscal years | 2005 | 713 | 100 | 52.0% | 18.1% | 118,780 | 212 |
| Lineages in all 20 fiscal years | 2024 | 713 | 120 | 55.1% | 18.2% | 122,203 | 230 |
| Lineages in FY2005 only | 2005 | 586 | 50 | 35.3% | 11.1% | 66,201 | 66 |
| Lineages in FY2024 only | 2024 | 282 | 128 | 61.9% | 17.4% | 49,980 | 182 |

Median t/day by generator status:

| Group | FY | With a generator | Without a generator | Continuous operation |
|:--|--:|--:|--:|--:|
| All records | 2005 | 300 | 50 | 46.9% |
| All records | 2024 | 240 | 60 | 67.9% |
| Lineages in both years | 2005 | 300 | 62 | 56.1% |
| Lineages in both years | 2024 | 300 | 70 | 63.0% |
| In both years, same asset episode | 2005 | 300 | 60 | 56.3% |
| In both years, same asset episode | 2024 | 300 | 72 | 63.0% |
| Lineages in all 20 fiscal years | 2005 | 300 | 62 | 56.1% |
| Lineages in all 20 fiscal years | 2024 | 300 | 70 | 63.1% |
| Lineages in FY2005 only | 2005 | 368 | 40 | 35.3% |
| Lineages in FY2024 only | 2024 | 196 | 40 | 80.9% |

Appearing and disappearing records are administrative, not verified openings or closures.

## 3. Thermal check

A heating value in the plausible range is reported for 5,806 of 6,511 RQ2 records (484 lineages). The yearly median lies between 8.09 and 8.74 MJ/kg. Coverage by cohort: Before 1990 89.9%, 1990-1999 89.8%, 2000-2009 89.0%, 2010 or later 87.8%.

Gross thermal conversion ratio = gross MWh/t x 3.6 / heating value (MJ/kg). It is gross
electricity over the reported energy content of the waste, not a verified plant efficiency.

| Cohort | Records | Median heating value (MJ/kg) | Median conversion ratio | Median gross MWh/t |
|:--|--:|--:|--:|--:|
| Before 1990 | 781 | 8.26 | 6.6% | 0.143 |
| 1990-1999 | 1,842 | 8.57 | 11.9% | 0.285 |
| 2000-2009 | 2,175 | 8.28 | 15.3% | 0.345 |
| 2010 or later | 1,008 | 8.50 | 19.6% | 0.476 |

Exact split of the gap in log gross MWh/t (standard errors in parentheses):

| Sample | Records | Cohort | Gap in gross MWh/t | Conversion-ratio part | Heating-value part |
|:--|--:|:--|--:|--:|--:|
| Records with a plausible heating value | 5,806 | Before 1990 | -1.252 (0.084) | -1.202 (0.087) | -0.050 (0.020) |
| Records with a plausible heating value | 5,806 | 1990-1999 | -0.702 (0.061) | -0.705 (0.064) | 0.003 (0.019) |
| Records with a plausible heating value | 5,806 | 2000-2009 | -0.267 (0.038) | -0.252 (0.039) | -0.015 (0.018) |
| Same, FY2007-FY2024 only | 5,339 | Before 1990 | -1.250 (0.088) | -1.201 (0.091) | -0.049 (0.020) |
| Same, FY2007-FY2024 only | 5,339 | 1990-1999 | -0.710 (0.062) | -0.713 (0.065) | 0.003 (0.019) |
| Same, FY2007-FY2024 only | 5,339 | 2000-2009 | -0.268 (0.038) | -0.253 (0.039) | -0.015 (0.018) |
| All RQ2 records (no heating value needed) | 6,511 | Before 1990 | -1.250 (0.078) | | |
| All RQ2 records (no heating value needed) | 6,511 | 1990-1999 | -0.690 (0.057) | | |
| All RQ2 records (no heating value needed) | 6,511 | 2000-2009 | -0.272 (0.036) | | |

The two parts sum exactly to the gap. The heating value is the municipality's reported
figure; FY2005-FY2006 values are converted from kcal/kg by a median rule in the parser,
so the second sample drops those years.

## 4. Capacity factor with and without start-year and last-year records

An annual ratio assumes a full year of operation. Each cell is the difference from the
2010-or-later cohort at the same processing capacity, furnace count, technology and year,
with its 95% confidence interval.

| Sample | Records | Lineages | Before 1990 | 1990-1999 | 2000-2009 |
|:--|--:|--:|:--|:--|:--|
| All records | 6,511 | 493 | +1.6% (-6.9 to +10.8) | +2.1% (-5.0 to +9.6) | -9.0% (-14.3 to -3.3) |
| Without start-year records | 6,330 | 476 | -7.8% (-15.5 to +0.5) | -7.0% (-13.3 to -0.2) | -16.1% (-20.9 to -11.0) |
| Without start-year and last-year records | 6,250 | 472 | -5.6% (-13.4 to +2.9) | -6.4% (-12.8 to +0.5) | -15.9% (-20.7 to -10.8) |

| measure                                     |   value |   of |
|:--------------------------------------------|--------:|-----:|
| start_year_records                          | 181.000 | 6511 |
| start_year_records_newest_cohort            | 148.000 |  181 |
| last_operating_year_records                 |  86.000 | 6511 |
| newest_start_year_records_fy2005_to_fy2014  |  34.000 |  102 |
| newest_median_capacity_factor_start_year    |   0.452 |  148 |
| newest_median_capacity_factor_year_after    |   0.685 |  142 |
| same_start_median_generator_size_change_pct |   0.000 |  173 |
| same_start_generator_size_changed_over_5pct |  47.000 |  173 |
| same_start_generator_size_up_over_5pct      |  34.000 |  173 |
