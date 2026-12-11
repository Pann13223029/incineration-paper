# Language Revision, Checkpoint 5: Literature Review

Prepared 11 December 2026 for the author's review. Plan:
[language-revision-plan.md](../../planning/language-revision-plan.md).
The full old text is in git at commit `c44ba64`
(`paper/manuscript/professor/paper.md`).

## Result

| Check | Result |
|:--|:--|
| Words in Section 2 | 2,128 (was 2,400) |
| Mean sentence length | 18.3 words (was 19.4); none over 35 words (was 10) |
| "rather than" | 0 (was 6) |
| "plant" | 0 (was 18); now "facility" throughout |
| "estimand" | 0 (was 3) |
| Word and PDF sources say the same thing | Yes (they differed in 9 places before) |
| Citations | Same 36 sources; none dropped |
| Whole thesis main text | 7,464 words (was 7,736) |

**Numbers.** None changed and none was lost.

## Headings changed

| Before | After |
|:--|:--|
| 2.2 Japan's municipal transition and operating context | 2.2 Japan's policy and operating context |
| 2.4 Infrastructure turnover, vintage, and persistence | 2.4 Infrastructure persistence and record linkage |
| 2.5 Methodological comparators and adaptation | 2.5 Closest studies and how this thesis differs |
| 2.6 Synthesis, research gap, and contribution | 2.6 Research gap and contribution |

## Changes by subsection

| Place | Before | After | Why |
|:--|:--|:--|:--|
| 2.1 | "Waste-to-energy (WtE) is not a single environmental outcome. It is a family of thermal-treatment arrangements that can provide waste-disposal service..." | "Waste-to-energy (WtE) is a family of thermal treatments that dispose of waste, recover electricity or useful heat, and produce emissions and residues at the same time." | Says what it is |
| 2.1 | "This thesis deliberately conditions on the observed Japanese incineration fleet." | "This thesis takes the Japanese incineration fleet as given." | Plain |
| 2.2 | "The Ministry maintains a high-efficiency waste-power facility development manual that linked facility support requirements to power-generation performance and published technical guidance for plant planning" | "The Ministry's high-efficiency waste-power facility development manual linked facility support to power-generation performance" | Shorter; the Word and PDF wording differed here |
| 2.2 | "The analysis therefore does not treat FY2011 or FY2012 as an exogenous breakpoint or estimate a Fukushima or FIT effect." | "The thesis therefore does not treat FY2011 or FY2012 as a breakpoint and does not estimate a Fukushima or FIT effect." | Plain |
| 2.2 | One 49-word sentence on the 1997 notice | Two sentences | Readable |
| 2.2 | Two separate paragraphs both saying that scale is not the whole story ("Scale is important... but it is not a complete decision rule" and "Scale is nevertheless not a fixed threshold") | One paragraph: Arai (2015), then Yoshida et al. (2018), then the feasibility factors | Removes the repetition. The sentence "Large, continuously operated plants can support steam conditions and generating equipment that are difficult to reproduce at small sites" was removed; the design-guidance paragraph makes the same point with numbers |
| 2.2 | One 51-word sentence listing the four efficiency minimums | Two sentences | Readable |
| 2.3 | "The literature also shows why the word *efficiency* requires qualification." | "The word *efficiency* needs care." | Plain |
| 2.3 | "The present design consequently separates two estimands... among positive-throughput, positive-output generator-years that pass stated engineering checks." (five sentences, 110 words) | "This thesis keeps two kinds of result apart: coverage of the whole fleet, and differences among the facilities that generate." (three sentences, 60 words) | The detail is in Section 3.3. Two sentences that previewed the RQ2 result were removed |
| 2.4 | "This thesis uses that literature as a conceptual warning rather than a tested causal theory." | "This thesis uses that literature as a caution and does not test it as a theory." | Plain |
| 2.4 | "This distinction explains why identity reconstruction is substantive... apparent entry and exit events will be manufactured by the database." | "How facilities are identified affects the results... the database will appear to show openings and closures that did not happen." | Plain |
| 2.4 | "The lineage and episode sensitivity analyses translate the general infrastructure literature into a testable question..." | Removed | Section 3.4 describes these checks |
| 2.4 | "formalises"; one 48-word sentence joined by a semicolon | "formalizes"; two sentences | American spelling; readable |
| 2.4 | "even plants of 100-300 t/day, the most common size, were only about one-third generating" | "only about one-third of facilities of 100-300 t/day, the most common size, generated electricity" | Clearer |
| 2.5 | "High-profile studies supply research logic, not a ready-made model." (the PDF said "Recent studies") | "Recent studies supply research logic, not a ready-made model." | One version |
| Table 1 | Title "Comparator gap matrix and transparent method adaptation"; columns "Comparator, Unit and time structure, Primary outcome, Longitudinal identity treatment, Gap retained for this thesis" | Title "Closest studies and how this thesis differs"; columns "Study, Unit and period, Main outcome, How facilities are followed, What this thesis does differently" | Plain labels; same six rows |
| 2.5 after table | A paragraph restating which study supplies what (60 words) | "This thesis does not copy the outcome models of these studies. It first links the records into lineages and then asks questions that those designs leave open." | It repeated the paragraph before the table |
| 2.6 ¶1 | Seven sentences, one per strand of literature | Four sentences | Shorter |
| 2.6 ¶2 | "The novelty claim is substantive before it is procedural." | "The contribution of this thesis is two reinterpretations of familiar national statistics." | States the contribution |
| 2.6 ¶3 | "This is not a systematic-review claim and does not assert that record linkage, coverage ratios, or component identities are individually new." | "This is not a claim from a systematic review, and it does not assert that record linkage, coverage ratios, or decompositions are new in themselves." | Plain; the limit on the claim is kept |

## The Word and PDF versions disagreed here

- **Table 1.** The Word table had longer cell text than the PDF table. Both now
  use one plain version, close to the shorter PDF wording.
- **Section 2.6.** The PDF version of the contribution paragraphs was shorter
  than the Word version and left out the sentence naming Sasao (2018) and Shino
  (2019) as foundations. Both now carry that sentence.

## Change to the checking tool

The checker now reads "Münster" and "°C" as the same text in the Word and PDF
sources, where the PDF source writes them in LaTeX form. File:
`code/publishing/26_check_thesis_text.py`.

## Points for the author's judgement

1. **Section 2.6 is the place where the thesis claims its contribution.**
   Please read the three paragraphs as a whole. The claim is the same as
   before, in plainer words, and it keeps both limits: "within the literature
   reviewed here" and "not a claim from a systematic review".
2. **Sections 2.2 and 2.4 contain the paragraphs added in the last revision**
   (the 1997 and 2019 notices, the design manual, Arai, record linkage, Davis,
   Foster, and the 2014 study group). Their facts and numbers are unchanged;
   only sentence length and wording changed.
3. **Length.** The thesis is now 7,464 words. The Conclusion is 172 words, so
   the final total will be about 7,450, above the 7,000 that was the loose
   target and well above the 6,500 minimum. Reaching 7,000 would mean cutting
   content, not wording: the most likely candidates are part of Section 2.2
   or Section 5.2.
