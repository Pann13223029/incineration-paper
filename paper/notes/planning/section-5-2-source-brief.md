# Section 5.2 Source Brief: Relation to Prior Research

Prepared 23 October 2026. This brief gives verified facts and reference
entries only. The prose is the author's to write.

## Where to write

Write in both professor sources under the existing heading
"Relation to prior research":

- `paper/manuscript/professor/paper.md`: under `### 5.3 Relation to prior research`
- `paper/manuscript/professor/paper.tex`: under `\subsection{Relation to prior research}`

Delete the comment block under each heading when you start. In the submitted
thesis this section becomes 5.2. Until it has at least 100 words, the build
shows a placeholder and prints a warning.

Then rebuild: `npm run thesis:build:assignment`.

Target: about 600 words in four paragraphs (A, B, C, D below). Each paragraph should say what the
earlier study found, what this thesis found, and whether the two agree, extend,
or qualify each other.

## Verified facts by paragraph

Facts below were checked against the original documents on 23 October 2026.
They are paraphrased, so write them in your own words and cite them.

### ¶A. Coverage and the national hierarchy (RQ1)

- **Cui et al. (2026)**, already cited. 975 Chinese plants with 2,151
  incinerators in 2023. They sort plants into three efficiency tiers and find
  38% work only as disposal facilities. Mean energy efficiency is highest in
  super-large incinerators (over 750 t/day), about 36% above small ones (under
  300 t/day).
  - Link: China shows a size hierarchy in efficiency. Your RQ1 shows Japan has
    a size hierarchy in *coverage*: 41.1% of records, but 80.1% of throughput
    and 70.5% of design capacity.
- **Liu et al. (2025)**, already cited. Chinese facility database 2000-2020.
  Expanding capacity cut emissions compared with landfill, but plants stay
  carbon-intensive because efficiency gains have been limited and plastic
  content keeps rising. Better sorting and equipment upgrades could halve
  carbon intensity by 2060.
  - Link: Japan's participation rose 19.50 points overall but only 2.19 among
    continuing lineages. Japan's gains came mostly from fleet turnover, not from
    upgrading existing plants. That is the effectiveness problem Liu et al.
    describe, seen from Japan's side.

### ¶B. Consolidation policy (RQ1 composition)

These are new sources, so add them to the reference list.

- **1997 notice** (Ministry of Health and Welfare, Eikan No. 173, 28 May 1997).
  It was issued mainly to cut dioxin emissions. It asked every prefecture to
  group municipalities into blocks able to run continuous incinerators of
  **300 t/day or more, with 100 t/day as the minimum**. It says continuous
  operation lets plants use waste heat for power generation efficiently, and
  that 300 t/day or more is desirable for that purpose.
- **2019 notice** (MOE, Kanjun-Tekihatsu No. 1903293, 29 March 2019). After
  1997, incinerators fell from 1,769 (FY1998) to 1,120 (FY2016). The share at
  100 t/day or more rose from about 30% to about 50%, and the average size from
  109 to 161 t/day. Consolidation and larger plants are expected to raise power
  efficiency and heat use. Regions should be able to run continuous plants of
  100 t/day or more, and those already at 100-300 t/day should consider 300 or
  more.
- **2024 notice** (MOE, Kanjun-Tekihatsu No. 24032923, 29 March 2024).
  Incinerators were down to 1,016 by FY2022, with about 60% at 100 t/day or
  more and an average of 172 t/day. It now recommends 300 t/day or more where
  feasible, and asks prefectures to plan to FY2050, with plans due by the end
  of FY2027. It notes that some prefectures have not made new plans because of
  coordination and resident difficulties.
- Link: your FY2005-only lineages (11.26% with installed capacity) look like the
  small plants that consolidation removed. Your FY2024-only lineages (64.54%)
  look like the large replacements.
- Caution: say "consistent with". Your panel does not record which plants were
  consolidated (see Section 5.4).

### ¶C. Scale and the uncovered fifth (RQ1, optional context)

The entry question (old RQ2) is cut from the thesis, so this paragraph no
longer discusses who adds a generator. Keep it short or fold it into ¶A/¶B.

- **Sasao (2018)**, already cited. Japanese incinerators. Incineration capacity
  and 24-hour operation raise both heat and electricity output.
  - Link: fits RQ1's hierarchy: generation sits in the large plants, which is
    why 41.1% of records cover 80.1% of throughput.
- **Yoshida et al. (2018)**, already cited. A case study of a small incinerator
  in Shirahama, Wakayama: even small plants can generate some electricity, and
  methane fermentation is an alternative.
  - Link: the 19.9% of throughput at operating non-generators is not
    automatically a list of projects (Section 5.3).

### ¶D. Gross MWh/t and generator sizing (RQ2, formerly RQ3)

- **Shino (2019)**, already cited. 22 incinerators in Tokyo's special wards,
  FY2012-2017. Generation per tonne can be measured precisely, but gross
  thermal efficiency depends on uncertain calorific values. **Three incinerator
  replacements raised overall gross thermal efficiency from 0.145 to 0.155**
  (+6.9%).
  - Link: improvement came through replacement, which matches your finding
    that cohort gaps are mostly installed sizing rather than lower annual use.
- **Grosso et al. (2010); Lombardi et al. (2015); Chen et al. (2012); Yeh
  (2020)**, already cited: efficiency definitions and DEA benchmarking. Your
  decomposition separates design from operation using only administrative
  fields.

### ¶E. Persistence and lock-in (RQ2; merge into ¶D if short of space)

- **Unruh (2000); Seto et al. (2016); Geels (2004)**, already cited.
- Your evidence: design-intensity rank persistence 0.995 and a
  within-to-total variance ratio of 0.016. Sizing is set at construction.
- **2024 notice**: plants built now may run until about 2050, so new plants
  should allow for future technology such as carbon capture (CCUS).
- **Yamada et al. (2023)**, already cited. Net zero for the waste sector needs
  plastics converted to biomass, recycling to raw materials, and CCUS at
  incinerators. Extending past plans is not enough.
  - Correction to the earlier plan: Yamada is about CCUS and plastics, not
    generator efficiency. The link is that both generator sizing and CCUS
    readiness are mostly decided when a plant is rebuilt.

## Reference entries to add

Use the existing style. Add each entry to both reference lists (Markdown and
LaTeX), in alphabetical order.

Ministry of Health and Welfare Japan. (1997). *Gomi shori no kōikika keikaku ni
tsuite* [On wide-area planning for municipal waste processing] (Eikan No. 173,
28 May 1997). https://www.env.go.jp/recycle/waste/3r_network/7_misc/koikika.pdf
(accessed 23 October 2026).

Ministry of the Environment Japan. (2019). *Jizoku kanō na tekisei shori no
kakuho ni muketa gomi shori no kōikika oyobi gomi shori shisetsu no shūyakuka
ni tsuite* [On wide-area processing and the consolidation of waste treatment
facilities for sustainable proper treatment] (Kanjun-Tekihatsu No. 1903293, 29
March 2019). https://www.env.go.jp/hourei/11/000652.html (accessed 23 October
2026).

Ministry of the Environment Japan. (2024). *Chūchōki ni okeru jizoku kanō na
tekisei shori no kakuho ni muketa gomi shori no kōikika oyobi gomi shori
shisetsu no shūyakuka ni tsuite* [On wide-area processing and the consolidation
of waste treatment facilities for sustainable proper treatment in the medium
and long term] (Kanjun-Tekihatsu No. 24032923, 29 March 2024).
https://www.env.go.jp/content/000228517.pdf (accessed 23 October 2026).

The thesis already has two "Ministry of the Environment Japan" entries for 2014
and 2026, so in-text citations stay unambiguous: (Ministry of Health and
Welfare Japan, 1997), (Ministry of the Environment Japan, 2019), (Ministry of
the Environment Japan, 2024).

## Before you rebuild

- [ ] Every claim about another study has a citation.
- [ ] All three new references are in both reference lists.
- [ ] Numbers from your own results match Sections 4.1-4.2.
- [ ] Refer to the two questions by topic or as RQ1/RQ2 (sizing is RQ2 in the
      thesis). Do not mention RQ3, Firth, odds ratios or entry models: the
      thesis build stops with an error if they appear.
- [ ] In `STRUCTURE_MD` in the build script, change "Section 5 interprets the
      findings" to "Section 5 interprets the findings in relation to prior
      research".
- [ ] Run `npm run thesis:build:assignment` and check that the "still empty"
      warning is gone.

## Update after the mock examination (23 October 2026)

- Word budget: the main text is now 9,979 words, so aim for about 600 words in
  5.2 to stay near 10,000 (the APU minimum is 6,500, so going over is allowed).
- Section 2.2 now cites the 1997 and 2019 notices, and the reference list
  includes both, so 5.2 can cite them directly.
- New finding to use in paragraph C: holding prior-year continuous operation
  fixed lowers the scale odds ratio from 6.72 to 3.85 (1.89-8.76). This fits
  Sasao (2018), who found that capacity and 24-hour operation both raise
  output, and the 1997 notice, which tied continuous furnaces to power
  generation.
- New finding for paragraph A: the 19.50-point rise splits into 2.19 points
  from continuing lineages, 9.02 from appearing records, and 8.29 from
  disappearing records (Melitz & Polanec, 2015).

## Update after the RQ2 cut (25 October 2026)

- Prof. Han advised cutting the entry question. The thesis now has two RQs:
  RQ1 coverage and fleet composition; RQ2 generator sizing (the old RQ3).
- Ignore the paragraph-C note above about continuous operation and the odds
  ratio; that analysis is no longer in the thesis.
- Word budget: the main text is now about 6,500 words by the strictest count
  (no tables, captions, equations or headings), so 5.2 at about 600 words
  brings it to about 7,100. Do not go shorter than that.

## Status (25 October 2026)

At the author's request, Claude drafted this text into both professor sources from the verified facts above. The author is reviewing and revising it. Check every sentence against the sources before submission, and update the AI-use declaration to say that parts of the text were drafted with AI assistance.
