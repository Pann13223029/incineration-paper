# Thesis Writing and Language Revision Plan (December 2026)

Prepared 11 December 2026 from a full read of
`paper/submission/graduation-research-ii/assignment-thesis.md` (Introduction to
Conclusion, about 7,800 words). This plan replaces the October revision plan
for everything except the second-reviewer link check.

## Status

| Step | State | Review notes |
|:--|:--|:--|
| 0. Single source | Done, 11 December 2026 (commit `4bae772`) | Rebuilt thesis identical except one appendix phrase |
| 1. Introduction | Approved by the author, 11 December 2026 | [01-introduction.md](../review/language-revision/01-introduction.md) |
| 2. Methodology | Approved by the author, 11 December 2026 | [02-methodology.md](../review/language-revision/02-methodology.md) |
| 3. Results | Approved by the author, 11 December 2026 | [03-results.md](../review/language-revision/03-results.md) |
| 4. Discussion | Approved by the author, 11 December 2026 | [04-discussion.md](../review/language-revision/04-discussion.md) |
| 5. Literature Review | Approved by the author, 11 December 2026 | [05-literature-review.md](../review/language-revision/05-literature-review.md) |
| 6. Conclusion and Abstract | Rewritten, with the final consistency pass; waiting for the author's OK | [06-conclusion-abstract.md](../review/language-revision/06-conclusion-abstract.md) |
| 7. Review fixes and three new analyses | Applied after a full read; waiting for the author's OK | [07-review-fixes.md](../review/language-revision/07-review-fixes.md) |
| 8. Trim toward 7,000 words | Main text cut from 8,123 to 7,527 words; waiting for the author's OK | [08-trim.md](../review/language-revision/08-trim.md) |

The checks in "Checks after every section" are run by
`code/publishing/26_check_thesis_text.py`. Its first run showed that the Word
and PDF sources already disagreed in about 20 paragraphs of Sections 1, 2, 4,
and 5 (differences that predate this revision). Each section's rewrite removes
them; the whole main text is now clean.

## Decisions (author, 11 December 2026)

| Question | Decision |
|:--|:--|
| Who edits | Claude edits the text; the author reviews a before/after list for each section |
| Depth | Deep rewrite: wording, sentence structure, and paragraph order where the argument is hard to follow |
| Voice | Plain academic throughout, in the style of the current Section 5.2 |
| Caveats | State each once in Methodology and once in Limitations; remove the repeats |
| Sections 5.2 and the new literature paragraphs | Included in the rewrite |
| Length | Let the main text shrink to about 7,000 words (APU minimum 6,500) |
| Versions | One version only: the submitted thesis becomes the single source |
| Review | Section by section, with the author's OK before the next section |

Defaults chosen without asking, easy to change:

- American spelling (already 22 of 23 uses for "utilization").
- Scope is the thesis only. The journal manuscript
  (`paper/manuscript/paper.md`, `.tex`) is not touched.
- Appendices get spelling and term consistency only, no rewrite.
- No number, table value, figure, citation, or analysis changes.

## What the review found

1. **Two voices.** Sections 1, 3, 4, and 5.1 use dense methods wording
   ("largest absolute point-estimate accounting component", three times;
   "annual repeated-cross-section installed-capacity prevalence"). Section 5.2
   and the newer literature paragraphs are much plainer.
2. **Defensive phrasing.** The main text has 77 "not" constructions, 19
   "rather than", and 19 "therefore". The Literature Review has 27 of the
   "not" constructions and the Discussion 20.
3. **Repeated caveats.** Not causal; a lineage is not a verified physical
   site; the component identity is accounting, not evidence. These recur in
   Section 3.5 (three times in 3.5.3 alone), the Figure 2 caption, Table 5,
   5.1, 5.4, and the Conclusion.
4. **Repeated numbers.** 80.1% appears 8 times, 41.1% 7 times, 70.5% 6 times,
   and the 19.50 versus 2.19 points pair 6 times. Section 5.1 restates Table 5
   almost word for word.
5. **Long sentences in the Discussion.** Its mean sentence length is 24 words
   (18 to 19 elsewhere), with 15 sentences over 35 words.
6. **Unclear or awkward sentences.** Examples: "The novelty claim is
   substantive before it is procedural" (2.6); "High-profile studies supply
   research logic, not a ready-made model" (2.5); "four transparent
   percentages rather than asking readers to follow several similar formulas"
   (3.4); the 41.9% versus 41.1% paragraph placed second in the Introduction.
7. **Leftovers from the entry cut.** Section 2.4 still discusses "apparent
   entry and exit events" and how first generation was installed. Section
   3.5.4 is a one-sentence subsection.
8. **Inconsistencies.** Mixed spelling (utilisation, decarbonisation,
   formalises, ageing beside American forms); several words for one thing
   (plant, facility, incinerator, record; sizing, design intensity, generator
   size); 19.5 beside 19.50; present and past tense mixed in Results and the
   Abstract.

## Step 0. Make the submitted thesis the single source

Today the submitted thesis is generated from a longer professor source by
`code/publishing/25_build_assignment_thesis.py`, which moves and replaces text
by matching phrases. A deep rewrite would break those matches, so this step
comes first and changes no wording.

1. Replace `paper/manuscript/professor/paper.md` and `paper.tex` with the
   current built thesis text (Markdown and LaTeX).
2. Reduce the build script to what is still needed: title page and date, the
   language and number checks, the guard against entry material, figures, and
   the Word and PDF builds.
3. Update the "Professor prose" row in `AGENTS.md`, the claims check, and the
   repo validator so they describe one thesis source.
4. Check: the rebuilt thesis must match the current one exactly, apart from the
   build date.

The longer professor version stays in git history (last at commit `bbef6a2`).
Its extra detail is already in Appendices A and B.

Markdown (for Word) and LaTeX (for PDF) remain two files. Every rewrite goes
into both, and a parity check compares them paragraph by paragraph after each
section.

## Style sheet

**Voice.** Short sentences, everyday verbs, active voice where the actor
matters. Target mean sentence length 18 words; split anything over 35. Say
what was found, then the one qualification that matters. Avoid "X, not Y"
unless the contrast is the finding.

**Terms.** One word per thing, defined at first use.

| Use | For | Instead of |
|:--|:--|:--|
| facility | one incineration facility in the data | plant, incinerator (except in the fleet name and when quoting sources) |
| record | one facility in one fiscal year | row, facility-year (outside Methodology) |
| lineage | a facility's linked records over time; defined once as "stable administrative lineage" | facility history, site |
| generator size | installed electrical capacity relative to processing capacity; defined once as "generator design intensity" | sizing, design intensity, installed sizing |
| capacity factor | annual use of installed capacity; defined once as a proxy | annual use, capacity-factor proxy |
| utilization | throughput relative to processing capacity | waste loading |
| processing capacity | the waste a facility is designed to process, in t/day | design capacity, waste-processing design capacity |
| gross MWh/t | electricity generated per tonne of waste | gross intensity, generation per tonne |
| coverage | share by facilities, tonnes, or processing capacity | participation, prevalence |
| start-year cohort | group by reported start year | vintage, reported facility start-year cohort (after first use) |

**Numbers.** Shares to one decimal (41.1%). Point changes to one decimal (19.5
and 2.2 points), except the one sentence in Section 4.2 that reports the exact
decomposition (19.50 = 2.19 + 9.02 + 8.29). Each headline number appears in the Abstract,
once in Results, at most once in the Discussion, and once in the Conclusion.

**Tense.** Present for what this thesis shows and what tables and figures
show. Past for data-processing steps and for what earlier studies found.

**Caveats, stated twice only.**

| Caveat | Defined in | Restated in |
|:--|:--|:--|
| Associations are descriptive, not causal | 3.3 | 5.4 |
| A lineage is an administrative link, not a verified physical site | 3.2 | 5.4 |
| Appearing and disappearing records are not verified openings or closures | 3.4 | 5.4 |
| The component identity is accounting, not independent evidence | 3.5 | 5.4 |
| Gross MWh/t is not net export, heat recovery, or thermal efficiency | 2.3 | 5.4 |
| Start year is not the generator installation date; cohort and age coincide | 3.5 | 5.4 |
| Linkage is not independently validated yet | 3.2 | 5.4 |

The empirical rules in `AGENTS.md` still apply in plain words. In particular,
the text must never call a lineage a physical site, an appearing record an
opening, or the linkage validated.

## Section order and work

One section per checkpoint, in this order. The Abstract and Conclusion come
last because they summarize the rest.

| # | Section | Now | Main work |
|:--|:--|--:|:--|
| 1 | Introduction | 876 | Open with the count-versus-tonnes contrast. Move the 41.9% versus 41.1% explanation to Methodology. Merge objectives with the research questions. Shorten the research questions themselves. |
| 2 | Methodology | 1,399 | Plain definitions of the four coverage measures and the identity. State each caveat once here. Fold 3.5.4 into 3.5.3. Cut the three restatements in 3.5.3 to one. |
| 3 | Results | 1,244 | Plain topic sentences. Replace "largest absolute point-estimate accounting component" with a plain statement plus the numbers. Explain the two capacity-factor results (equal utilization versus common controls) in two clear sentences. Remove interpretation that belongs in the Discussion. |
| 4 | Discussion | 1,671 | Merge Table 5 and the bold answers in 5.1 into one short answer per question. Split long sentences in 5.2 and check every fact against the two source briefs. Keep 5.3 short. Rewrite 5.4 as the single home for restated caveats. |
| 5 | Literature Review | 2,422 | Biggest section. Reorder 2.5 and 2.6 into one gap-and-contribution section with a plain statement of what is new. Remove entry leftovers from 2.4. Cut hedging sentences that only say what the thesis does not do. |
| 6 | Conclusion and Abstract | 167 + 178 | Rewrite last, in the final vocabulary. Keep the Abstract under 250 words. |

Expected length after all six: about 6,900 to 7,300 words. If a section's cut
would take the total below 6,700, stop and ask.

## Checks after every section

1. **Numbers frozen.** A script lists every number in the section before and
   after. Any number added, lost, or changed is reported and must be explained.
2. **Citations frozen.** The same sources are cited before and after, unless a
   removed sentence was the only place a source was used (reported).
3. **Markdown and LaTeX parity.** Same paragraphs, same numbers in both.
4. **Build and validators.** `npm run thesis:build:assignment`, the claims
   check, the repo validator, and the entry-material guard all pass. The
   claims check still shows its one long-standing local failure
   (`canonical_stage_hashes`).
5. **Word count** reported against the 6,500 minimum.
6. **Before/after list** for the author: each changed paragraph with a
   one-line reason, plus anything that needs the author's judgement.

Each approved section is one commit on `thesis-submission-fixes`,
fast-forwarded into `main`. Pushing waits for the author's word.

## Not part of this revision

- **AI-use declaration.** The author is rewriting it. It must keep the phrase
  "During the preparation of this thesis, the author used", and it must now
  say that AI tools redrafted the language of the whole thesis and that
  Section 5.2 and parts of the Literature Review were drafted with AI
  assistance from verified sources.
- **Second-reviewer link check.** Still open; see Part 3 of
  [graduation-thesis-revision-plan.md](graduation-thesis-revision-plan.md).
  When it is done, the "not independently validated" wording in 3.2 and 5.4
  changes to the result.
- **Progress deck and script.** Updated at the end if the wording of a headline
  finding changes.
