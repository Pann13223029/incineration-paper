# Refinement Plan, 26 December 2026

**Status: all nine steps were applied on 26 December 2026**, after the author
approved them. Section 10 records the outcome. Sections 1 to 9 are the plan as it
was written, before any change.

This plan covers the thesis as pushed in commit `64c72c8`. Every reviewer finding and what happened to it is listed in
[six-reviewer-findings-2026-12-26.md](../review/six-reviewer-findings-2026-12-26.md).

## 1. Where the thesis stands

The data, tables and main argument hold. No headline number has to change:
41.1%, 80.1%, 70.5%, 2.2 of 19.5 points, 79.1%, and Table 9 all reproduce.

It is not ready to submit yet, for three reasons:

1. **One headline claim fails a test.** "Their generators are not used less"
   depends on records from facilities' partial first years.
2. **The national figure in Section 4.4 is already published.** The Ministry
   reports it every year. Citing it turns a weak spot into outside validation.
3. **Some source facts are wrong or incomplete.** These concern the feed-in
   tariff (FIT) data, the grant rule, and the closest earlier study.

## 2. How this was checked

| Check | Result |
|:--|:--|
| Claims check, repo check, paper check, unit tests, text check | All pass |
| Independent recount | 367 of 367 values match |
| Six reviewers | 108 findings |
| Two verifiers, told to disprove each finding | 87 confirmed, 19 partly confirmed, 1 already settled, 1 rejected |
| One critic | 21 groups, plus 10 points the others missed |

The checks passed while these problems were present. They compare the text with
the data. They cannot tell whether a sample suits a claim or a source says more
than we report.

Claude also tested the most serious points separately:

| Point | Result |
|:--|:--|
| Capacity factor without 181 start-year records | -7.8%, -7.0%, -16.1%, instead of +1.6%, +2.1%, -9.0% |
| Generator size without them | -79.0%, -58.5%, -23.3%: almost no change |
| Table 9 without start-year records | Coverage 43.7%, generator size 41.6%: almost no change |
| Ministry's figure for all waste | 177 kWh/t in FY2005 and 340 in FY2024. Our records give 178 and 339 |
| Total generation in FY2024 | Ministry 10,448 GWh; our records 10,457 GWh |
| FIT column in the raw workbooks | Present in FY2020-FY2024, absent before |
| 12%-25% efficiency rule | The cited manual limits it to projects up to FY2013 |
| Sasao (2018) | The abstract says operating years lowered electricity output |
| Share of the national rise from turnover | 55%, 70% or 70%, depending on the method |

## 3. What the reviewers agreed on

- **The message works.** The first-time reader retold the main point, both
  questions and all three findings after one reading.
- **Section 4.3 is the hardest part.** The reader would have stopped at Table 7.
  The grader and language editor also asked for this passage to be shortened.
- **The Discussion is the weakest section.** The simulated grader gave it 12 of
  20 and the thesis 84 of 120. It repeats results more than it interprets them.
- **Keep these:** the "Put simply" and "What the thesis finds" paragraphs, the
  worked example, Figure 1, Table 1, Table 5, and headings that state findings.

## 4. Decisions for the author

| # | Decision | Recommendation |
|:--|:--|:--|
| 1 | Which file is submitted, Word or PDF? | Check the course instructions. The Word file has no contents list, page numbers or table lines, so it needs repair only if it is the one submitted |
| 2 | Change the answer to RQ2 on capacity factor? | Yes. Report both samples in Table 7 and rest the answer on the one without partial first years |
| 3 | Reword RQ1 as three short questions? | Yes, after telling Prof. Han Ji. The meaning does not change |
| 4 | Length | Accept about 8,700 words. Reaching 8,000 would mean dropping the new discussion |

Decision 2 has an alternative: remove the 181 records from the whole RQ2
sample. That is cleaner, but it changes Tables 2, 6-8 and A.1-A.4 and the
outputs shared with the journal manuscript. The main result would move only
from 79.1% to 79.0%.

## 5. The steps

"Must" means wrong, or likely to cost marks. "Should" clearly improves the
thesis. Each text below replaces existing text and goes into both `paper.md`
and `paper.tex`.

### Step 1. Correct the capacity-factor answer (must)

**Problem.** Annual ratios assume a full year, but a first year is often partial.
In the newest cohort the median capacity factor is 0.452 in the start year and
0.685 a year later. Those records make the newest cohort look worse, so the
older ones look equal.

**Analysis.** Add the check to the pipeline, the claims check and the recount.
Add a ninth row to Table A.2: 6,330 records from 476 lineages.

**Table 7.** Keep the raw medians and the all-records column. Replace the
equal-utilization column, which stays in Table A.1.

| Cohort | All records | Without start-year records |
|:--|--:|--:|
| Before 1990 | +1.6% (-6.9 to +10.8) | -7.8% (-15.5 to +0.5) |
| 1990-1999 | +2.1% (-5.0 to +9.6) | -7.0% (-13.3 to -0.2) |
| 2000-2009 | -9.0% (-14.3 to -3.3) | -16.1% (-20.9 to -11.0) |

**Text before Table 7:**

> Capacity factor needs more care. The medians in Table 6 are lower in every
> older cohort, but the cohorts differ in facility size, technology, and the
> years in which they are observed. Table 7 therefore compares them at the same
> processing capacity, technology, and year. It then repeats the comparison
> without records from a facility's own start year. A first year is often only
> part of a year, which lowers its capacity factor. Of these 181 records, 148
> are in the newest cohort.

**Text after Table 7:**

> On all records, the two oldest cohorts are within about 2% of the newest, and
> both CIs include zero. Without start-year records they are 7% to 8% lower, and
> the 2000s cohort is 16.1% lower. Older cohorts therefore use their generators
> about as fully as the newest or somewhat less. In every older cohort, this
> difference is smaller than the difference in generator size.

**Other places:**

| Place | New wording |
|:--|:--|
| Section 1.1 | "How fully the generators are used differs less." |
| Section 5.1 | "They use those generators about as fully or somewhat less." |
| Section 6 | "and how fully the generators are used differs less" |
| Section 5.4 | Add: "Annual ratios assume a full year of operation, so a facility's first or last year understates its capacity factor and utilization." |
| Section 3.5.2 | Make the model without utilization the main one |
| Section 3.5.3 | Delete the paragraph that starts "The decomposition cannot hold utilization fixed" |
| Figure 2, Panel B | Plot both columns of Table 7, with open and filled markers. Shorten the caption |
| Table 8 | Unchanged. Point to the new row of Table A.2 |

### Step 2. Credit the Ministry's figure and rewrite the opening of Section 4.4 (must)

**Problem.** The thesis presents the figure as its own. One sentence also
describes the sample wrongly: only two of the Section 3.5.1 checks were applied,
which gives 267 and 404 records, not 260 and 401.

**Section 1, second paragraph:**

> The first problem is what the published statistics leave out. The Ministry of
> the Environment reports that 415 of 991 incineration facilities, or 41.9%, had
> power-generation equipment in fiscal year (FY) 2024 (Ministry of the
> Environment Japan, 2026a). The records used here give 41.1%, because the
> Ministry counts facilities slightly differently (Section 3.4). The Ministry
> also reports gross electricity per tonne of all incinerated waste. It rose from
> 0.177 megawatt-hours (MWh) in FY2005 to 0.340 MWh in FY2024 (Ministry of the
> Environment Japan, 2007, 2026a). The count gives a small facility the same
> weight as a large one. The ratio does not show why it rose. Neither shows how
> much waste the generating facilities handle.

**Section 4.4, opening:**

> The two answers meet in one national figure: gross electricity per tonne of
> all waste. The Ministry publishes this figure, at 0.177 MWh for FY2005 and
> 0.340 MWh for FY2024. The records used here give almost the same values, 0.178
> and 0.339. To split the figure into factors, records outside the gross MWh/t
> and capacity-factor bounds of Section 3.5.1 are removed, which gives 0.171 and
> 0.338. The figure therefore almost doubled.
>
> It equals throughput coverage (RQ1) multiplied by gross MWh/t at the generating
> facilities (RQ2). In FY2005, 59.4% of the waste went to facilities generating
> 0.288 MWh/t. In FY2024, 79.7% went to facilities generating 0.425 MWh/t.
> Generation rose by about half, while recorded waste fell by 22%, from 39.8 to
> 30.8 million tonnes. What this thesis adds is the split of the rise into four
> factors (Table 9).

**Also:**

- Section 2.6: say that the level is published and the split is new.
- Appendix B.2: explain why the bounds are needed. Eleven records in FY2008 and
  FY2019 report output about 1,000 times too high.
- Appendix B.3: give the rise in generation both ways, 47% on all records and
  53% within the bounds. Explain the step from 267 to 260 records.
- References: add the Ministry's FY2005 results (2007), and split the 2026 entry
  into the results report (2026a) and the dataset (2026b).

### Step 3. Correct what the thesis says about its sources (must)

| Place | Now | Change to |
|:--|:--|:--|
| 2.2, second point | The workbooks do not record FIT accreditation | "The workbooks do not record grant support. They record FIT use only from FY2020, eight years after the FIT began, so the thesis does not estimate a Fukushima or FIT effect." |
| 2.2, second point | FY2014 subsidy for private operators | Delete. It did not apply to municipalities |
| 2.2, fourth point | The 12%-25% rule, in the present tense | It applied from FY2009 to FY2013. An energy recovery rate that counts useful heat replaced it in FY2014 (Arai, 2015). Name the main grant, created in FY2005 |
| 2.2, Uno (2015) | 11.9%, undated | "The fleet average has risen slowly, from 11.5% in FY2005 to 14.6% in FY2024." |
| 2.5, 5.2, Table C.1 | Sasao's age result is missing | See the text below |
| 3.1, B.4 | Only the "sold" columns are mentioned | Say that outside supply is reported from FY2009 and sales from FY2018, with no consistent series |
| 5.2 | Compares carbon in China with electricity in Japan | "The Japanese records report no emissions, so the two countries cannot be compared on carbon." |
| 5.2 | "extend it to the whole fleet" | "extend it to generating facilities across the country" |

**Section 2.5, Sasao:**

> Sasao (2018) is the closest precedent. That study follows 635 Japanese
> incinerators that recover heat or electricity over 2007-2015. Electricity
> output rises with processing capacity and 24-hour operation, and it falls with
> operating years. The estimate combines whether a facility generates with how
> much it generates, and it does not separate generator size from capacity
> factor. This thesis separates all three.

Before printing them, open Arai's Table 2 for the 15.5%-26.5% rates, and the
FY2005 report for the 11.5% average. A reviewer read both; Claude has not.

### Step 4. Replace the Abstract and straighten the Introduction (must)

**Abstract, 248 words.** One replacement, because six findings touch it:

> The share of incineration facilities that generate electricity is widely
> quoted, but a count does not show how much waste they handle or why their
> output differs. This thesis examines both for Japan's municipal incinerators
> from fiscal year (FY) 2005 to FY2024, using 23,593 records linked over time
> into 1,690 facility lineages. In FY2024, 41.1% of facility records reported a
> generator, yet facilities that generated electricity handled 80.1% of recorded
> waste, and facilities with a generator held 70.5% of processing capacity. The
> count therefore hides the volume of waste covered. The share of records with a
> generator rose by 19.5 percentage points from FY2005, but by only 2.2 points
> among the 732 lineages observed in both years. Among facilities that generate,
> those started before 1990 have 79.1% less generating capacity than those
> started in 2010 or later, after adjusting for facility size, technology, and
> year. How fully the generators are used differs much less. Gross electricity
> per tonne of all waste almost doubled, as generation rose by about half and
> waste fell by 22%. Wider coverage and larger generators relative to facility
> size each account for about two-fifths of the rise. Of the facilities of 100
> tonnes per day or more started since 2010, 134 of 135 generate, while few
> existing facilities added generators. Whether a facility generates therefore
> appears to be settled mainly when it is built or rebuilt. The results are
> descriptive and identify no causal effect. Older facilities that closed before
> FY2005 are not observed.

**Section 1.1:**

- Put the three objectives in the same order as the three problems.
- Delete "a precondition for both". Section 5.4 says the annual coverage figures
  need no linking.
- RQ1: "How did the share of facility records reporting a generator change from
  FY2005 to FY2024? How does that share compare with the share of waste handled
  by facilities that generate electricity, and with the share of processing
  capacity at facilities with a generator? How much of the change remains among
  lineages observed in both years?"
- Say "larger generators for their size" at first use. The average generator grew
  by only 6% in kilowatts, while the average generating facility became a fifth
  smaller.

**Section 2.6.** State the gap as what earlier studies cannot show: whether
existing facilities added generators or were replaced, and whether older ones have
smaller generators or use them less.

### Step 5. Strengthen the evidence on timing (should)

This is the central conclusion, and the data support it better than the thesis
shows.

- **First records.** Among facilities of 100 t/day or more that started since
  2005, all but two had a generator in their first operating record. The reviewer
  counted 130 of 132. Claude gets 126 of 128 by lineage and 170 of 172 by asset
  episode, so define the unit in the code before printing a number.
- **Rebuilding.** Nine of the 22 existing facilities that began to generate
  report a start year at least five years later, which suggests rebuilding.
- **Net gain.** Replace "16 generators added on net" with: "Among the 732
  lineages, 29 gained a generator and 13 no longer report one, of which 11 were
  idle in FY2024."
- **Size.** Every facility of 300 t/day or more started since 1990 generates
  (152 of 152). The break near 70 t/day matches the Ministry's manual, which says
  generators are often difficult to install below that size.
- **Missed links.** Say that the search cannot find a site rebuilt under a new
  start year. Of the 182 appearing lineages with a generator, 98 share a
  municipality code with a disappearing one.
- **Unclear sentences.** Fix "The second group is also larger", the start-year
  comparison, and "The 145 such facilities" with the verifiers' wording.

### Step 6. Make the Discussion interpret, not repeat (should)

**Sections 4.4 and 5.1.** Stop giving 45% as a fact of the data:

> The same rise can also be divided by group of lineages, as in Section 4.2.
> These shares cannot be added to those in Table 9. Appearing and disappearing
> records account for at least two-thirds of the rise in coverage and in
> generator size. For the national figure as a whole they account for more than
> half: 55% by the method of Section 4.2 and 70% by two other common methods
> (Appendix B.3).

**Section 5.3, new paragraph:**

> Replacement is not the only route. National grants also support major
> improvement of equipment at existing facilities. Because existing facilities
> have seldom started to generate (Section 4.2), extending the life of one
> without a generator may postpone electricity recovery. Size matters as well.
> Processing capacity at the generating facilities grew by 21% between FY2005 and
> FY2024, while the waste they handled grew by 4%. A rising MWh per tonne can
> therefore partly reflect unused capacity.

**Section 5.3, heat:**

> Many facilities without a generator still use heat. The Ministry reports that
> 710 of 991 facilities use waste heat in some form, against 415 with power
> generation (Ministry of the Environment Japan, 2026a).

**Section 5.1.** Finish both answers:

- RQ1: add the 70.5% of processing capacity.
- RQ2: replace "These data cannot separate the two" with the 6.6% to 19.6% ratio
  already printed in Table A.3, described as approximate.

**Sections 4.3 and 5.4.** Take one position on aging: unlikely for generator size,
because installed capacity is a rated figure, but still possible for capacity
factor and utilization.

**Optional.** The Ministry's grant page lists electricity per tonne as the energy
target in municipal plans. One sentence would show why Table 9 matters in
practice.

### Step 7. Cut and simplify (should)

- Cut about 335 words of repetition from the main text, using the critic's
  selection from the language editor's list. This pays for Steps 5 and 6.
- Use one name, "generator size", and drop "design intensity".
- Before Table 8, add: "Gross MWh/t is a product and quotient of its parts, so
  percentage gaps do not add up. Logarithms turn it into a sum."
- Delete the unused reported-age model from Appendix B.3 (about 200 words).
- State the status of the link review once, in plain words.

### Step 8. Rebuild, then fix the files and the deck (must)

1. Update the claim guards and the recount with the text, then run the full
   rebuild and every check.
2. Repair the Word file if Decision 1 needs it. In either case, make its appendix
   wording match the PDF.
3. Do one layout pass: the half-empty page before Table 1, Table A.1, table notes,
   and Figure 1. View every page.
4. Update the deck last. Remove "not used less" and "old is not lazy", credit the
   Ministry on slide 15, and replace "Nobody had linked 20 years of records".
5. Script, section 6: "I set them before looking at the results" can stay only if
   there is a dated record.

### Step 9. Test again and release (must)

1. A new first-time reader reads the whole PDF. Section 4.3 is the test.
2. The methods examiner checks only Steps 1, 2, 5 and 6.
3. Commit. Push only when the author asks.

## 6. Order and size

| Step | Priority | Depends on | Main-text words |
|:--|:--|:--|--:|
| 1. Capacity factor | Must | Decision 2 | -200 |
| 2. Ministry's figure | Must | None | +70 |
| 3. Source facts | Must | None | +90 |
| 4. Abstract and Introduction | Must | Steps 1 and 2; Decision 3 | -10 |
| 5. Timing evidence | Should | None | +105 |
| 6. Discussion | Should | Steps 1 to 3 | +155 |
| 7. Cuts | Should | Steps 1 to 6 | -320 |
| 8. Rebuild, files, deck | Must | Text final; Decision 1 | 0 |
| 9. Re-test | Must | Step 8 | 0 |

The total stays near 8,700 words. The word changes are estimates. If time is
short, Steps 1 to 4, 8 and 9 are the smallest set that makes the thesis ready.

## 7. What not to do

- Do not reopen the headline results or add a third research question.
- Do not switch Table 9 to all records. Wrong units break the FY2008 and FY2019
  totals.
- Do not add the 33 possible missed links to the main results before people have
  checked them.
- Do not advise municipalities to build at 70 t/day. Report the break and stop.
- Do not paste in every reviewer's text. Together they add about 1,100 words.
- Do not polish sentences further after Step 7.
- Do not edit the AI-use section, the title or the title-page date. Those are the
  author's.

## 8. Work only people can do

- Two people check the 51 selected links, then the 33 possible missed links if
  there is time.
- Prof. Han Ji approves the title and the shorter RQ1.
- The author confirms the submission file, the deadline and the title-page date,
  and rewrites the AI-use section.

## 9. Limits of this review

- The readers, grader and examiner are AI agents. Their marks are not a forecast.
- The consistency reviewer opened the list of settled decisions, so that review
  was not fully blind. The first-time reader did not report opening it.
- Liu et al. (2025) and Han et al. (2025) were checked from abstracts only.
  Several method sources were checked for publication details only.
- No reviewer opened the Word file in Word.

## 10. Outcome

- **Capacity factor.** The answer is now "about as fully or somewhat less". Table 7
  shows all records and the records without start years. Leaving out last-year
  records as well gives 5.6%, 6.4%, and 15.9% lower, close to the second column.
- **Re-test.** Four fresh AI readers read the revised thesis: a first-time reader,
  a methods examiner, a source checker, and a consistency checker. The first-time
  reader answered all six quiz questions. No finding changed a main result. They
  raised 79 points, and nearly all were applied.
- **Length.** The main text is 9,165 words, more than the 8,700 expected. The
  re-test asked for explanations that took the space.
- **Word file.** Its styles, tables, contents list, and page numbers were rebuilt,
  and its document and footer now pass the Word format check. Nobody has opened it
  in Word yet. The page numbers in its contents list appear after Update Field.
- **Still open.** Section 8 is unchanged: the link review, the supervisor's view on
  RQ1 and the title, the AI-use section, the title-page date, and the choice of
  file to submit.
