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
| Without generators of 500 kW or less | 6,338 | 473 | -1.13 (-1.44) | -0.56 (-0.75) | -0.23 (-0.22) |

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
| Without generators of 500 kW or less | 127% | 135% | 95% | 1,134 |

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

| measure                                        |   value |   of |
|:-----------------------------------------------|--------:|-----:|
| start_year_records                             | 181.000 | 6511 |
| start_year_records_newest_cohort               | 148.000 |  181 |
| last_operating_year_records                    |  86.000 | 6511 |
| newest_start_year_records_fy2005_to_fy2014     |  34.000 |  102 |
| newest_median_capacity_factor_start_year       |   0.452 |  148 |
| newest_median_capacity_factor_year_after       |   0.685 |  142 |
| same_start_median_generator_size_change_pct    |   0.000 |  173 |
| same_start_generator_size_changed_5pct_or_more |  47.000 |  173 |
| same_start_generator_size_up_5pct_or_more      |  34.000 |  173 |
| same_start_median_mwh_per_t_change_pct         |  17.799 |  173 |
| same_start_median_waste_change_pct             | -20.879 |  173 |
| same_start_correlation_mwh_per_t_with_waste    |  -0.031 |  173 |

## 5. Further checks

Lead of generator size over capacity factor (difference between the two log gaps). A negative
value means that generator size is the larger part of the gap.

| sample                                         |   records | cohort      |   size_minus_factor |   standard_error |   ci_low |   ci_high |
|:-----------------------------------------------|----------:|:------------|--------------------:|-----------------:|---------:|----------:|
| All records                                    |      6511 | Before 1990 |              -1.581 |            0.097 |   -1.771 |    -1.390 |
| All records                                    |      6511 | 1990-1999   |              -0.903 |            0.078 |   -1.057 |    -0.749 |
| All records                                    |      6511 | 2000-2009   |              -0.173 |            0.061 |   -0.293 |    -0.054 |
| Without start-year records                     |      6330 | Before 1990 |              -1.479 |            0.098 |   -1.672 |    -1.287 |
| Without start-year records                     |      6330 | 1990-1999   |              -0.807 |            0.078 |   -0.960 |    -0.653 |
| Without start-year records                     |      6330 | 2000-2009   |              -0.089 |            0.060 |   -0.208 |     0.029 |
| FY2005-FY2014 only                             |      2882 | Before 1990 |              -1.540 |            0.121 |   -1.779 |    -1.302 |
| FY2005-FY2014 only                             |      2882 | 1990-1999   |              -0.900 |            0.114 |   -1.124 |    -0.676 |
| FY2005-FY2014 only                             |      2882 | 2000-2009   |              -0.184 |            0.098 |   -0.376 |     0.007 |
| FY2005-FY2014 only, without start-year records |      2815 | Before 1990 |              -1.291 |            0.116 |   -1.519 |    -1.063 |
| FY2005-FY2014 only, without start-year records |      2815 | 1990-1999   |              -0.654 |            0.109 |   -0.867 |    -0.441 |
| FY2005-FY2014 only, without start-year records |      2815 | 2000-2009   |               0.043 |            0.089 |   -0.132 |     0.218 |

The third column is a count where the measure is a share or a count, and a standard error
clustered by lineage where the measure is an elasticity or a gap. Dropping generators of
500 kW or less selects records by the outcome itself, so it is a sensitivity check only.

| measure                                                |    value |   of_or_standard_error |
|:-------------------------------------------------------|---------:|-----------------------:|
| adjacent_year_pairs                                    | 5794.000 |                nan     |
| utilization_elasticity_of_capacity_factor              |    1.006 |                  0.050 |
| utilization_elasticity_of_mwh_per_t                    |    0.056 |                  0.051 |
| mean_mwh_per_t_change_waste_fell_pct                   |    0.878 |               3536.000 |
| mean_mwh_per_t_change_waste_did_not_fall_pct           |    0.901 |               2258.000 |
| small_generator_records                                |  173.000 |                 21.000 |
| installed_capacity_elasticity_all                      |    1.532 |                  0.044 |
| installed_capacity_elasticity_without_small_generators |    1.411 |                  0.034 |
| offsite_heat_share_Before 1990_pct                     |   65.132 |                869.000 |
| offsite_heat_share_1990-1999_pct                       |   67.284 |               2051.000 |
| offsite_heat_share_2000-2009_pct                       |   44.904 |               2443.000 |
| offsite_heat_share_2010 or later_pct                   |   31.098 |               1148.000 |
| gap_with_offsite_heat_Before 1990                      |   -1.231 |                  0.077 |
| gap_without_offsite_records_Before 1990                |   -1.166 |                  0.133 |
| size_gap_without_offsite_records_Before 1990           |   -1.399 |                  0.139 |
| gap_with_offsite_heat_1990-1999                        |   -0.667 |                  0.054 |
| gap_without_offsite_records_1990-1999                  |   -0.517 |                  0.074 |
| size_gap_without_offsite_records_1990-1999             |   -0.704 |                  0.085 |
| gap_with_offsite_heat_2000-2009                        |   -0.263 |                  0.035 |
| gap_without_offsite_records_2000-2009                  |   -0.240 |                  0.039 |
| size_gap_without_offsite_records_2000-2009             |   -0.250 |                  0.043 |
| records_without_offsite_heat                           | 3111.000 |               6511.000 |
| waste_weighted_heating_value_fy2005_mj_kg              |    8.749 |                208.000 |
| heating_value_coverage_fy2005_pct_of_waste             |   78.462 |                267.000 |
| waste_weighted_heating_value_fy2024_mj_kg              |    8.991 |                358.000 |
| heating_value_coverage_fy2024_pct_of_waste             |   88.563 |                404.000 |
| heating_value_share_of_national_rise_pct               |    3.992 |                nan     |
| grant_12_percent_kw_per_t_day                          |   12.222 |                nan     |
| grant_25_percent_kw_per_t_day                          |   25.463 |                nan     |
| reaches_grant_size_Before 1990                         |    2.000 |                 22.000 |
| reaches_grant_size_1990-1999                           |   14.000 |                 99.000 |
| reaches_grant_size_2000-2009                           |   61.000 |                124.000 |
| reaches_grant_size_2010 or later                       |  132.000 |                156.000 |
