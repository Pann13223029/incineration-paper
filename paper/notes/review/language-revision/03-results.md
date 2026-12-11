# Language Revision, Checkpoint 3: Results

Prepared 11 December 2026 for the author's review. Plan:
[language-revision-plan.md](../../planning/language-revision-plan.md).
The full old text is in git at commit `045c41d`
(`paper/manuscript/professor/paper.md`).

## Result

| Check | Result |
|:--|:--|
| Words in Section 4 | 1,256 (was 1,340) |
| Mean sentence length | 16.4 words (was 18.6); none over 35 words (was 4) |
| "rather than" | 0 (was 4) |
| Word and PDF sources say the same thing | Yes (they differed in 9 places before) |
| Citations | Same 2 sources |
| Whole thesis main text | 7,786 words (was 7,870) |

**Numbers.** All 148 distinct numbers in the section are still there and none
changed.

## The Word and PDF versions disagreed here

Before this checkpoint the two versions of Section 4.2 were not the same text.
The Word version had three things the PDF version lacked:

- the median generator size, gross intensity, and capacity factor for each
  start-year cohort (12 numbers);
- the confidence intervals for the three installed-capacity differences;
- the two coefficients 0.302 and 0.198.

Both versions now carry the fuller text, so the PDF gains these numbers. If the
shorter PDF version was the intended one, say so and they come out of both.

## Changes by paragraph

| Place | Before | After | Why |
|:--|:--|:--|:--|
| Opening | "Gross MWh/t remains a composite gross-output ratio rather than an independent efficiency measure." | "Section 4.1 uses all records, and Section 4.2 uses the records that pass the engineering checks (Table 2)." | The caveat is in Section 3.5.1 |
| 4.1 heading | "RQ1: facility counts understate waste-volume coverage" | "RQ1: facility counts understate the share of waste covered" | Plain |
| 4.1 ¶1 | "Annual repeated-cross-section installed-capacity prevalence rises from 21.6%..." | "Facility coverage rises from 21.6% of records in FY2005 to 41.1% in FY2024." | Uses the term defined in 3.4 |
| 4.1 ¶2 | "The lineage diagnostic changes the interpretation of that 19.50-percentage-point rise." | "Little of the 19.50-percentage-point rise in facility coverage comes from continuing facilities." | States the finding |
| Table 3 | Title "Endpoint fleet-composition diagnostic"; rows "All endpoint records", "Endpoint-common lineages", "Endpoint-common same-episode lineages", "FY2005-only lineages" | Title "Facility coverage in FY2005 and FY2024, by group of lineages"; rows "All records", "Lineages in both years", "In both years, same asset episode", "Lineages in FY2005 only" | Plain labels; numbers unchanged. The Word and PDF column headings also differed and now match |
| 4.1 ¶3 | "this pattern is consistent with a substantial contribution from changing observed fleet composition rather than widespread conversion among continuing lineages. Appearing and disappearing records do not identify physical construction or closure..." | "The national rise is therefore consistent with a change in the composition of the recorded fleet, with little conversion among continuing lineages." | The appear/disappear caveat is in Section 3.4 |
| 4.1 ¶4 | "Holding the installed-capacity state fixed therefore isolates a 5.3-percentage-point denominator difference." | "Counting only active facilities raises coverage by 5.3 points." | Plain |
| 4.1 ¶5 | "469 operating non-generators"; "Installed-capacity and positive-output states are therefore reported separately rather than forced into one binary partition." | "The 469 facilities that process waste without generating"; "so the two conditions are reported separately" | Plain |
| 4.1 ¶7 | "...and it does not measure internal electricity use, net export, heat recovery, or project cost." | Removed; the sentence on the remaining 19.9% stays | These limits are in Section 5.4 |
| 4.2 heading | "RQ2: cohort differences show a substantial installed-sizing component" | "RQ2: cohorts differ mainly in generator size" | Plain |
| 4.2 ¶2 | "Within a fiscal year, start-year cohort and plant age coincide, so these gaps combine design vintage, ageing, and survival." | Removed | Now stated once in Section 3.5.2 |
| 4.2 ¶3 | One 41-word sentence with three estimates and their intervals; "that equality is a change of outcome scale, not independent replication" | Two sentences; "which restates the same result on a different scale" | Readable |
| 4.2 ¶4 | One 40-word sentence on the mechanical link | Three sentences: "For a given heat input, a smaller generator runs closer to its rating. The higher capacity factors of the older cohorts at equal utilization therefore partly reflect their smaller generators and do not by themselves show better operation." | Readable |
| Table 4 | Title "Common-control cohort decomposition of log gross MWh/t"; columns "Generator design", "Waste-loading contribution", "Sum/direct" | Title "Decomposition of cohort differences in log gross MWh/t"; columns "Generator size", "Utilization", "Total" | The three fixed terms; numbers unchanged |
| 4.2 ¶6 | "Installed sizing is the largest absolute point-estimate accounting component in every older cohort." | "Generator size is the largest part of the gap for every older cohort." | Plain |
| Figure 2 caption | 96 words, with "do not estimate causal mediation" and "not a verified generator-installation date" | 84 words. Says that the figure's label "Generator design" means generator size and "Waste loading" means utilization | Caveats are in Section 3; the figure itself is unchanged, so the caption maps its labels to the thesis's terms |
| 4.2 ¶7 | "...but it is not a production function with exogenous inputs." | "Both throughput and installed capacity are associated with annual output." | The causal caveat is in Section 3.3 |
| 4.2 ¶8 | "Sizing is therefore mostly a between-asset design attribute, while annual capacity factor varies much more within assets." | "Generator size is mostly a design attribute that differs between assets, while capacity factor varies much more within an asset over time." | Plain |

## Change to the checking code

Three automatic claim checks looked for the old wording next to a number (for
example "engineering-valid" next to 6,511, or "positive output" next to 40.4%).
They now also accept the plain wording ("engineering checks", "electricity
output", "report a generator", "lineages"). The numbers they check are the
same. File: `code/analysis/08_verify_claims.py`.

## Points for the author's judgement

1. **Fuller text in the PDF.** See "The Word and PDF versions disagreed here".
2. **Figure 2 labels.** The figure still prints "Generator design", "Waste
   loading", and "Common-control component accounting". The caption explains
   them. Redrawing the figure with the new terms is outside this revision
   (no figure changes), and can be done separately.
3. **Caveats removed from the Results.** Five caveat sentences came out because
   Sections 3.2 to 3.5 now state them. Section 5.4 (Limitations) states them
   the second time.
