# Literature Review Source Brief: Strengthening Section 2

Prepared 25 October 2026, after the RQ2 (entry) cut. This brief gives verified
facts, suggested placement and reference entries only. The prose is the
author's to write, in your own words, with citations.

## Why Section 2 needs work now

The review was built for three questions. With two left, four gaps show:

1. **RQ1's main finding has no literature anchor.** "The rise came from the
   list of plants changing, not from old plants upgrading" is supported only
   by a method citation (Melitz & Polanec, 2015). Examiners will expect the
   literature on how aggregate change splits into within-unit improvement
   versus entry and exit.
2. **RQ2 (generator sizing) has thin support.** Nothing in Section 2 says why
   older Japanese plants should have smaller generators. Japanese sources show
   exactly that: required efficiency rises with plant size, and steam
   conditions rose after 2000.
3. **Section 2.4 is still framed around "transition" and entry.**
4. **Record linkage is a core method with no literature in Section 2.**

Target: about 600-800 words in total. This also moves the main text clear of
the 6,500-word minimum (it is about 6,500 by the strictest count before 5.2).

## Where to write

Write in both professor sources (`paper/manuscript/professor/paper.md` and
`paper.tex`), in Section 2, then rebuild with `npm run thesis:build:assignment`.

Two cautions:

- Refer to the questions by topic ("the coverage question", "the sizing
  question") or not at all. The professor sources still number sizing as RQ3,
  and the thesis build stops with an error if "RQ3", "Firth" or "odds ratio"
  appear in the submitted text.
- The build's RQ2 cut edits two sentences in Section 2.4 by matching their
  wording ("lineage, and large configuration changes create separate asset
  episodes", "how much do transition inferences depend on the continuity
  definition?"). If you rewrite those sentences, the build will stop and name
  the marker; tell Claude and the cut will be updated.

## ¶A. Fleet turnover: within-plant change versus entry and exit (RQ1)

Suggested place: Section 2.4 (see ¶C for the new title), or the end of 2.3.

- **Foster, Haltiwanger & Krizan (2001).** New source. An influential study of
  how an industry-wide total changes: they decompose it into change within
  continuing plants, reallocation between them, and the contribution of
  entering and exiting plants, and find that entry and exit are a significant
  source of aggregate change in US manufacturing.
  - Link: your RQ1 asks the same question about generator coverage. The
    19.50-point rise splits into 2.19 points from continuing lineages and
    17.3 from appearing and disappearing records.
- **Melitz & Polanec (2015)**, already cited. The decomposition you use is
  their refinement of this literature, so cite it here as the method that
  follows from the question, not only in Section 3.
- **Japan Environmental Sanitation Center (2014).** New source. Report of its
  study group on the future of waste power generation (July 2014), p. 7: even
  100-300 t/day plants, the most common size, were only about one-third
  generating, and plants under 100 t/day, about half of all incinerators,
  hardly generated at all. It names this as one of the reasons national
  waste power was low.
  - Link: if generation sits in large plants and consolidation removes small
    ones (Section 2.2 already cites the 1997 and 2019 notices), coverage can
    rise through turnover with little change inside continuing plants. That is
    the pattern RQ1 finds.

## ¶B. Plant size, steam conditions and generator vintage (RQ2)

Suggested place: Section 2.2, after the paragraph beginning "Scale is
important in this literature", or in 2.3 after the efficiency paragraph.

- **Ministry of the Environment Japan, high-efficiency waste power manual**
  (already cited as "n.d."; it is dated: first issued March 2009, revised
  March 2010 and March 2018). Verified in the 2018 PDF:
  - The grant requires a minimum power-generation efficiency that rises with
    plant size: 12% at 100 t/day or less, 15.5% at 150-200, 17% at 200-300,
    20% at 450-600, 23% at 1,000-1,400, and 25% above 1,800 t/day.
  - The stated reason: small plants have lower efficiency because smaller
    turbine generators are less efficient.
  - Boilers were almost always designed at 3 MPaG and 300 °C or below; after
    2000, better boiler design and superheater materials made 4 MPaG and
    400 °C standard. Raising steam conditions from 3 MPaG × 300 °C to
    4 MPaG × 400 °C is expected to add 1.5-2.5 points of efficiency.
  - Suggestion: update the reference from "(n.d.)" to "(2018)" (see below).
- **Uno (2015)**, already cited, abstract: the average generation efficiency of
  all facilities was about 11.9%, while facilities due for completion in the
  next five years averaged 20% or more.
- **Arai (2015).** New source. Trends in municipal incinerator development:
  high-efficiency generation used to be thought impractical at about
  100 t/day or less, but recent small plants (70-100 t/day, built or planned
  2013-2016) were reaching 10.2-19.1% efficiency, attributed to competitive
  bidding and design-build-operate contracts.
  - Link for ¶B as a whole: these sources predict that newer cohorts have
    larger generators per tonne of capacity because design standards rose,
    not because the same equipment is run harder. That is what RQ2 finds:
    sizing, not capacity factor, is the largest part of every cohort gap.
    Arai also shows the gradient is not fixed by size alone, which supports
    your caution that the 19.9% of throughput at non-generators is not
    automatically a list of projects.

## ¶C. Reframe Section 2.4 around persistence and vintage (RQ2)

- New title suggestion: "Infrastructure turnover, vintage, and persistence".
- Keep Geels (2004), Unruh (2000) and Seto et al. (2016).
- **Davis, Caldeira & Matthews (2010).** New source. Existing long-lived
  energy infrastructure commits future emissions for decades, because capital
  is used until it is retired.
  - Link: generator design intensity is set at construction and barely moves
    afterwards (adjacent-year rank persistence 0.995; within-to-total
    variance ratio 0.016, Section 4.2). A plant's generator size is
    effectively fixed for its life, so the fleet changes mainly as plants are
    replaced, which ties RQ2 back to RQ1.
- Remove or rewrite remaining sentences about "transition inferences" so the
  section is about turnover and persistence.

## ¶D. Record linkage (method context)

Suggested place: Section 2.4, in the paragraph that begins "This distinction
explains why identity reconstruction is substantive". Two or three sentences.

- **Fellegi & Sunter (1969).** New source. The classic probabilistic
  framework: each record pair is classed as a link, a non-link or a possible
  link, choosing error rates for false links and missed links.
- **Doidge & Harron (2019).** New source. Linkage errors (missed links and
  false links) can show up as missing data, measurement error or unrepresentative
  samples, and so bias results; they set out how to identify which mechanism
  matters for a given analysis.
- **Harron et al. (2020)**, already cited in Appendix B: assessing linkage
  quality in cohort studies.
  - Link: you used transparent deterministic rules instead of a probabilistic
    model because there is no labelled training data, and you made linkage
    error testable (golden-link and permutation tests, 16 flagged uncertain
    links, the blinded review packet). A false link would make a continuing
    plant look like an exit plus an entry, which is exactly the kind of error
    RQ1's endpoint comparison is sensitive to.

## Reference entries to add

Use the thesis's existing APA style. Add each to both reference lists in
alphabetical order.

Arai, K. (2015). Shichōson tō no gomi shōkyaku shisetsu no seibi・un'ei no dōkō
[Trends in the development and operation of municipal waste incineration
facilities]. *Material Cycles and Waste Management Research*, *26*(2),
136-143. https://doi.org/10.3985/mcwmr.26.136

Davis, S. J., Caldeira, K., & Matthews, H. D. (2010). Future CO2 emissions and
climate change from existing energy infrastructure. *Science*, *329*(5997),
1330-1333. https://doi.org/10.1126/science.1188566

Doidge, J. C., & Harron, K. L. (2019). Reflections on modern methods: Linkage
error bias. *International Journal of Epidemiology*, *48*(6), 2050-2060.
https://doi.org/10.1093/ije/dyz203

Fellegi, I. P., & Sunter, A. B. (1969). A theory for record linkage. *Journal of
the American Statistical Association*, *64*(328), 1183-1210.
https://doi.org/10.1080/01621459.1969.10501049

Foster, L., Haltiwanger, J. C., & Krizan, C. J. (2001). Aggregate productivity
growth: Lessons from microeconomic evidence. In C. R. Hulten, E. R. Dean, &
M. J. Harper (Eds.), *New developments in productivity analysis* (pp.
303-372). University of Chicago Press.

Japan Environmental Sanitation Center. (2014). *Kongo no gomi hatsuden no
arikata ni tsuite* [On the future of waste power generation]. Retrieved October
25, 2026, from
https://www.jesc.or.jp/Portals/0/images/activity/pdf/gomihatsuden_houkokusyo.pdf

Replace the existing manual entry:

Ministry of the Environment Japan. (2018). *Kōkōritsu gomi hatsuden shisetsu
seibi manyuaru* [High-efficiency waste power generation facility development
manual] (Rev. ed.). Retrieved October 25, 2026, from
https://www.env.go.jp/content/900534340.pdf

and change the in-text citation "(Ministry of the Environment Japan, n.d.)" to
"(Ministry of the Environment Japan, 2018)".

## Checked and left out

- Psomopoulos, Bourka & Themelis (2009, *Waste Management* 29(5), 1718-1724)
  is a real US waste-to-energy review, but the claim that it shows larger
  plants recover energy more efficiently came from a secondary summary and
  could not be confirmed in the paper itself. The Ministry manual makes the
  scale point directly for Japan, so it is the better source.

## Before you rebuild

- [ ] Every new claim has a citation; facts are paraphrased, not translated
      word for word.
- [ ] New references are in both reference lists; the manual is now (2018).
- [ ] No "RQ3", "Firth" or "odds ratio" in the new text.
- [ ] Run `npm run thesis:build:assignment`; if it stops on a Section 2.4
      marker, ask Claude to update the cut.

## Status (25 October 2026)

At the author's request, Claude drafted this text into both professor sources from the verified facts above. The author is reviewing and revising it. Check every sentence against the sources before submission, and update the AI-use declaration to say that parts of the text were drafted with AI assistance.
