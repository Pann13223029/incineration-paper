# Code Workspace

The code layer has three responsibilities: `analysis/` creates canonical
evidence, `publishing/` turns existing evidence and manuscript sources into
review artifacts, and `review/` builds explicitly noncanonical review tools and
simulations.

## Directory Roles

| Path | Responsibility | Main entry point |
|:--|:--|:--|
| `analysis/` | Parse sources, document provenance, reconstruct longitudinal identity, estimate models, run audits, and verify claims | `analysis/07_rebuild_analysis.py` |
| `publishing/` | Synchronize evidence, export submission files, build journal/thesis PDFs and slides, and validate repository format gates | npm commands in `package.json` |
| `review/` | Build reviewer packets, simulate conservative stress cases, and recompute the thesis numbers independently, without changing canonical evidence | `npm run review:build:event-verification`, `npm run review:simulate:linkage`, `npm run review:recompute` |

## Canonical Analysis Order

| Order | Script | Responsibility |
|:--|:--|:--|
| 1 | `02b_build_raw_data_manifest.py` | Preflight exactly 20 nonempty FY2005-FY2024 workbooks, then record hashes, byte sizes, URLs, sheets, headers, and selected columns. |
| 2 | `02_parse_facility_panel.py` | Parse the preflighted MOE workbooks into 23,599 source rows and fail on any missing or duplicate year. |
| 3 | `02a_build_facility_identity.py` | Collapse exact duplicates and construct 23,593 unique records, 1,690 stable administrative lineages, and 1,767 asset episodes; expose uncertain links. |
| 4 | `02c_build_linkage_validation_packet.py` | Build the blinded clerical-review packet and separate answer key. |
| 5 | `04_eda_facility.py` | Build descriptive summaries and audit model-frame inputs. |
| 6 | `05_fleet_decomposition.py` | Separate participation, throughput and design-capacity coverage, conditional intensity, and endpoint composition. |
| 7 | `11_link_and_turnover_checks.py` | Split national electricity per tonne of all waste into coverage, generator size, capacity factor, and utilization; report start-year evidence on appearing and disappearing lineages and generation by size and start year. |
| 8 | `05a_power_adoption.py` | Retain the higher-dimensional sparse-entry specification and pathway outputs as sensitivities. |
| 9 | `05_panel_regression.py` | Build component frames and legacy component sensitivities. |
| 10 | `05b_scientific_revision.py` | Fit revision-frozen entry models, 1,999 bootstraps, support-aware risks, collinearity and event diagnostics, raw-kW models, and the shared-control component decomposition. |
| 11 | `06_robustness.py` | Test component results across windows, weights, bounds, and within-episode designs. |
| 12 | `06a_data_quality_sensitivity.py` | Audit sample flow, ages, engineering bounds, heating values, and duplicates. |
| 13 | `06b_identifier_gap_audit.py` | Audit official-code gaps, code-regime resets, and restored lineage continuity. |
| 14 | `10_review_sensitivities.py` | Write the thesis sensitivity tables: cohort gaps under ten checks, capacity factor with and without start-year records, size against capacity factor, the heating-value check, and the utilization, off-site heat, and grant-size checks. |
| 15 | `12_facility_change_checks.py` | Read the owners' new, closed, suspended, and transferred reports from the workbooks; compare them with the lineages; classify gained generators; reconcile with the Ministry's counts; and compare closures with new facilities by municipality code. |
| 16 | `13_second_record_linkage.py` | Link the records again with match probabilities and repeat the coverage split. A sensitivity check, not a validation of the links. |
| 17 | `08_verify_claims.py` | Verify registered paper-facing claims and stale-language guards. |

`publishing/thesis_word_layout.py` sets
the styles, tables, contents list, and page numbers of the Word thesis.

The numbering is historical; the order in `07_rebuild_analysis.py` is authoritative.
`03_grid_emission_factors.py` remains available only as a noncanonical contextual
stage and is not evidence for the current paper.

## Shared Contracts

- `analysis/identity_utils.py` owns deterministic identity matching and asset-episode rules.
- `analysis/panel_utils.py` owns sample definitions, engineering validity, and model-frame construction.
- `analysis/rare_event_utils.py` owns Firth logistic fitting and stable-lineage bootstrap routines.
- `stable_site_id` is an audited administrative lineage, not proof of one immutable physical site.
- Official facility code cannot serve as a persistent panel key: it is absent in FY2010-FY2012 and has zero overlap from FY2019 to FY2020.
- Administrative disappearance is not modeled as physical closure.
- Gross MWh/t is a descriptive output ratio, not an independent efficiency outcome.

## Commands

```bash
npm run analysis:rebuild
npm run review:build:event-verification
npm run review:simulate:linkage
npm run review:recompute
npm run paper:sync
npm run paper:check
npm run claims:verify
npm run paper:export:nopdf
npm run paper:build:latex
npm run paper:build:professor
npm run repo:check
```

Do not hand-edit `output/`, `output/manifests/`, `paper/evidence/current/`, or generated submission files to compensate for code changes. Rebuild the evidence, synchronize the paper snapshot, and resolve any claim-check failure at its source.

`review:recompute` writes nothing: it rebuilds the thesis numbers from the
identified panel with its own code and exits with an error if any differs.
Review simulations write only under `paper/notes/review/simulations/`. The
external-event packet is a blank research aid under `paper/notes/review/`.
Neither is evidence, neither enters stage manifests, and neither may be
described as completed human validation or peer review.
