# Examiner-Review Sensitivity Checks

Whole-lineage bootstrap: 499 replications per model, seed 20261023.
Primary frame: 31 of 35 events occur in the 5,930 rows with prior-year continuous operation.

## Entry models (300-versus-100 t/day odds ratio)

| Check | Rows | Events | OR | 95% CI | Continuous-operation OR (95% CI) |
|:--|--:|--:|--:|:--|:--|
| Primary (reproduction) | 15,154 | 35 | 6.72 | 4.36-12.53 |  |
| Primary + prior-year continuous operation | 15,154 | 35 | 3.85 | 1.89-8.76 | 3.94 (1.43-17.98) |
| All events, missing-age indicator | 15,255 | 55 | 7.64 | 5.46-14.13 |  |
| All events, no age term | 15,255 | 55 | 6.70 | 4.87-11.38 |  |
| All events, missing-age indicator + continuous operation | 15,255 | 55 | 4.26 | 2.46-8.99 | 5.07 (1.72-22.83) |

## Absolute risk: Firth vs intercept-corrected (FLIC), per 1,000 plant-years

| Quantity | Firth | FLIC |
|:--|--:|--:|
| Standardized risk at 24 t/day | 0.68 | 0.64 |
| Standardized risk at 60 t/day | 1.37 | 1.28 |
| Standardized risk at 100 t/day | 2.53 | 2.37 |
| Standardized risk at 120 t/day | 3.29 | 3.07 |
| Standardized risk at 300 t/day | 16.66 | 15.59 |
| Mean predicted vs observed annual risk | 2.47 | 2.31 |

The last row compares the Firth mean prediction (left) with the observed rate (right).

## All-record installed-capacity change, FY2005 to FY2024

| Component | Value |
|:--|--:|
| total change (points) | 19.50 |
| continuing lineages (points) | 2.19 |
| appearing records (points) | 9.02 |
| disappearing records (points) | 8.29 |
| continuing lineages | 732 |
| appearing lineages | 282 |
| disappearing lineages | 586 |

Components sum exactly to the total (Melitz and Polanec, 2015). Appearing and disappearing records are administrative, not verified openings or closures.
