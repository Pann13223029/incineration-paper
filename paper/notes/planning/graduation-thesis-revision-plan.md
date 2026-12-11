# Graduation Thesis Revision Plan (October 2026)

**Superseded (11 December 2026).** Parts 1 and 2 are done, and the thesis now asks
two questions, so the three-question details below are historical. Only Part 3
(the second-reviewer link check) is still open. The current plan is
[language-revision-plan.md](language-revision-plan.md).

Two jobs remain for the Moodle version
(`paper/submission/graduation-research-ii/assignment-thesis.*`):

1. Write a new Discussion subsection that relates the findings to the
   literature. The template requires it, and Section 5 currently cites one
   source.
2. Bring the main text (Introduction to Conclusion) under 10,000 words without
   dropping any finding.

The assignment version is generated from `paper/manuscript/professor/paper.md`
and `paper.tex` by `code/publishing/25_build_assignment_thesis.py`. Write the
new text in both professor sources, then rebuild with
`npm run thesis:build:assignment`.

**Status (23 October 2026):** Part 2 is done in the build (main text 9,564
words before 5.2). Part 1 is open: until a section titled "Relation to prior
research" exists, the build inserts a visible placeholder as Section 5.2 and
prints a warning.

## Part 1. New Section 5.2: Relation to prior research

Placement: the heading "Relation to prior research" now exists in both
professor sources, just before "Evidence-bound implications". Write under it.
Verified sources, corrections to the table below, and reference entries are in
[section-5-2-source-brief.md](section-5-2-source-brief.md). Section 5.3 (implications for academia, practice, and society) is
already written by the build. Target 700-900 words, five paragraphs. Each paragraph should follow the same pattern: what the prior study
found, what this thesis found, and whether they agree, extend, or qualify each
other.

| ¶ | Finding | Sources already cited | What to argue | New source to find |
|:--|:--|:--|:--|:--|
| A | RQ1: 41.1% of records vs 80.1% of throughput | Cui et al. (2026); Liu et al. (2025); MOE (2026) | Cui et al. find an efficiency hierarchy concentrated in large Chinese plants. Japan shows a comparable hierarchy in *coverage*: recovery sits where most waste is processed. Liu et al. argue for effectiveness over expansion; the 2.19-point endpoint-common rise suggests Japan's gains came through fleet turnover rather than retrofitting existing plants. | — |
| B | RQ1 composition + RQ2 scale | Sakai et al. (2011) | The 1997 MOE consolidation guidance asked prefectures to form blocks able to run continuous incinerators of **300 t/day or more (minimum 100 t/day)**. The thesis's 300-vs-100 t/day contrast and the fleet-turnover finding line up with that policy design. Say this is consistent with consolidation, not proof of it, because the panel does not record which plants were consolidated. | MOE (1997) *Gomi shori no kōikika keikaku ni tsuite*, https://www.env.go.jp/recycle/waste/3r_network/7_misc/koikika.pdf; the March 2019 MOE notice on wide-area processing and facility consolidation (find it on env.go.jp); optionally the JSMCWM 2025 review of consolidation trends |
| C | RQ2: entry rises with scale | Yoshida et al. (2018); Uno (2015); ANRE (2017); MOE (2014); Sasao (2018) | Uno's high-efficiency technologies and the FIT and subsidy programmes favour larger continuous plants, which fits the scale gradient. Yoshida et al. show small plants still have technical options, so scale is a screening marker, not a rule. Sasao links policy to output; this thesis cannot observe policy exposure, so the two are complementary. | — |
| D | RQ3: gross MWh/t mostly reflects generator sizing | Shino (2019); Sasao (2018); Grosso et al. (2010); Lombardi et al. (2015); Chen et al. (2012); Yeh (2020) | Shino compares generation per tonne across Tokyo plants. The cohort results show much of that ratio is installed sizing fixed at construction, so per-tonne comparisons should condition on design intensity before being read as operating performance. R1 and DEA studies already separate boundaries and activities; the decomposition gives a data-light version of the same idea for national administrative data. | — |
| E | RQ3 persistence: design-intensity rank persistence 0.995, within-asset variance share 0.016 | Unruh (2000); Seto et al. (2016); Geels (2004); Yamada et al. (2023) | Generator sizing barely changes within an asset, so improvement arrives mainly at rebuild or replacement. That is the infrastructure lock-in pattern described by Unruh and Seto et al. It also means the efficiency gains assumed in net-zero scenarios such as Yamada et al. depend on replacement timing, not only on operating practice. | — |

Optional sixth paragraph (waste hierarchy): Sakai et al. (2008) show
unit-charging reduces residual waste. Lower throughput lowers utilization *U*,
which changes gross MWh/t through the identity even with no engineering change.
That links RQ3 back to the hierarchy argument in Section 2.1 (Astrup et al.;
Brunner & Rechberger; European Commission, 2017).

After adding 5.2, extend the structure paragraph (`STRUCTURE_MD` in the build
script): "Section 5 interprets the findings in relation to prior research…".

## Part 2. Getting under 10,000 words (done)

Implemented by `apply_word_cuts` in the build script, so the professor profile
keeps its full text. Result: the Markdown/Word main text fell from 11,757 to
9,564 words (prose 8,321, tables 948, captions 295); the PDF fell from 48 to 46
pages. Cut 13 was folded into a shorter 3.5.4, and the moved diagnostics went
to a new Appendix C rather than Appendix B. The original plan follows.

Current main text (Introduction to Conclusion): about 10,400 words of prose
plus about 1,070 words in tables and 300 in figure captions, so about 11,800
in total. The new 5.2 adds about 800. The cuts below remove about 3,300
without dropping a finding. Material moved to appendices stays in the thesis
but leaves the main-text count.

| # | Cut | Where | Saves | Content lost? |
|:--|:--|:--|--:|:--|
| 1 | Move the linkage algorithm steps, golden-link and permutation tests, and the clerical-review packet description to a new Appendix C; keep a 150-word summary | 3.2 (681 words) | ~450 | No, moved |
| 2 | Move the engineering-bounds justification paragraph to Appendix C | 3.6.1 | ~200 | No, moved |
| 3 | Replace the prose that repeats Table 4 (event attacks, alternative capacity forms, leave-one-prefecture, reporting state, VIFs) with two sentences pointing to the table | 4.2 | ~350 | No, the table keeps every number |
| 4 | Move the accounting-consistency diagnostic, rank persistence, and robustness paragraphs to Appendix B | 4.3 | ~400 | No, moved; cite persistence numbers in new 5.2¶E |
| 5 | Delete the three "Answer first" paragraphs; their content is in 5.2 "Direct answers". This also removes interpretation from Results, as the template asks | 4.1-4.3 | ~150 | No |
| 6 | Merge 5.1 (Table 6) with "Direct answers"; they make the same three points twice | 5.1-5.2 | ~250 | No |
| 7 | State each standard caveat once in 5.4 Limitations, then cut repeats elsewhere ("not causal", "administrative lineage, not a physical site", "accounting identity, not independent evidence", "gross output is not net export"). There are about 100 "does not / is not / cannot" phrases now | All sections | ~700 | No; caveats stay in Limitations and Methods definitions |
| 8 | Shorten 1.2 significance; academic, practical, and social significance return in 5.3 | 1.2 (463) | ~200 | No |
| 9 | Drop the "What this design changes" paragraph; it repeats Table 6 | 2.6 | ~130 | No |
| 10 | Drop the RQ reader-map table; Table 2 already lists each frame and estimand | 1.1 | ~125 | No |
| 11 | State the FY2024 40.4%/46.4%/46.6% denominator percentages once, not three times | 4.1, Conclusion | ~150 | No |
| 12 | Trim the Conclusion's number list to the three headline findings plus future research (the template asks for future research there) | 6 | ~80 | No |
| 13 | Merge 3.5.4 into Table 4's notes; the table already lists each check and its purpose | 3.5.4 | ~150 | No |

Expected result: about 9,300 words in the main text, including the new 5.2 and
tables. Order of work: write 5.2 first, then do cuts 7, 3, 4, and 1, which give
the biggest savings for the least rewriting.

Check the count after each pass. The APU minimum is 6,500 words, so there is
plenty of room.

## Part 3. Linkage check (ready)

`paper/notes/review/linkage-check/linkage-check-worksheet.xlsx` covers the 51
highest-risk links (all 35 modeled-event links and all 16 accepted uncertain
links), shuffled and blinded. Two people each fill one reviewer sheet. Then run:

```bash
.venv/bin/python code/review/33_score_linkage_check.py
```

It writes `linkage-check-results.md` next to the worksheet, with raw agreement,
Cohen's kappa, agreement with the algorithm, and the pairs to adjudicate. The
answer key (`output/linkage_validation_key.csv`) is not tracked in git;
regenerate it with `code/analysis/02c_build_linkage_validation_packet.py` if it
is missing. Once the check is done, replace the "outstanding validation" wording
in Sections 3.2 and 5.4 with the result.
