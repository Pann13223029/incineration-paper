---
title: "What the Facility Count Hides"
subtitle: "Electricity Recovery at Japan's Municipal Incinerators, FY2005–FY2024"
author:
  - Pann Phetra
  - "Student ID: 13223029"
  - "Supervisor: Prof. Han Ji"
  - College of Sustainability and Tourism
  - Ritsumeikan Asia Pacific University
date: "25 December 2026"
---

# Abstract

The share of incineration facilities that generate electricity is widely
quoted, but a count does not show how much waste they handle or why their
output differs. This thesis examines both for Japan's municipal incinerators
from fiscal year (FY) 2005 to FY2024, using 23,593 records linked over time
into 1,690 facility lineages. In FY2024, 41.1% of facility records reported a
generator, yet facilities that generated electricity handled 80.1% of recorded
waste, and facilities with a generator held 70.5% of processing capacity. The
count therefore hides the volume. The share of records with a generator rose by
19.5 percentage points from FY2005, but by only 2.2 points among the 732
lineages observed in both years. Among facilities that generate, those started
before 1990 have 79.1% less generating capacity than those started in 2010 or
later, after adjusting for facility size, technology, and year. Their
generators are not used less. Gross electricity per tonne of all waste almost
doubled, as generation rose by 53% and waste fell by 22%. Wider coverage and
larger generators each account for about two-fifths of the rise. Of the
facilities of 100 tonnes per day or more started since 2010, 134 of 135
generate. Whether a facility generates therefore appears to be settled mainly
when it is built or rebuilt. The results are descriptive and identify no causal
effect. Start-year differences combine design standards, aging, and survival.

**Keywords:** municipal solid waste, incineration, waste-to-energy, Japan,
generator sizing, capacity factor

# 1. Introduction

Japan's municipal waste system relies heavily on incineration, which reduces
the volume of waste, treats it hygienically, and releases heat that can
generate electricity. Recovering that electricity does not make incineration
preferable to prevention, reuse, or recycling. Its value depends on facility
design, the properties of the waste, how the energy is used, and the wider
waste and electricity systems (Astrup et al., 2009, 2015; Brunner & Rechberger,
2015; European Commission, 2017). Research on Japan likewise looks beyond
whether a facility generates electricity at all (Uno, 2015; Tabata & Tsai,
2016; Yamada et al., 2023).

The first problem is that the headline national statistic is a count of
facilities. The Ministry of the Environment's summary for fiscal year (FY) 2024
reports that 415 of 991 incineration facilities, or 41.9%, have
power-generation equipment (Ministry of the Environment Japan, 2026). A count
gives a small facility that runs for part of the day the same weight as a large
facility that runs continuously, although the two handle very different amounts
of waste. It shows how widely generators are installed, but not how much waste
the generating facilities handle or how much processing capacity they hold.

A second problem is following the same facility over time. The Ministry's
annual workbooks have no identifier that lasts the whole period: facility codes
are missing for FY2010-FY2012, and every code changes between FY2019 and
FY2020. If the codes were used as they stand, facilities that simply continued
would look new, and any comparison of the same facilities over time would be
distorted.

A third problem is the usual performance measure, gross electricity generated
per tonne of waste, in megawatt-hours per tonne (MWh/t). This ratio mixes three
things. The first is generator size: how large the generator is relative to the
facility's processing capacity. The second is capacity factor: how fully the
generator is used over the year. The third is utilization: how fully the
processing capacity is used. Read as a single measure of how well a facility
operates, it can make a difference in design look like a difference in
operation.

This thesis addresses the three problems in one national study of facility
records from FY2005 to FY2024. It has three objectives, one for each problem.
The first is to link each facility's annual records into a continuous history,
here called a stable administrative lineage, before making any comparison over
time. The second is to measure coverage by facilities, by tonnes of waste, and
by processing capacity. The third is to separate gross MWh/t into generator
size, capacity factor, and utilization. The aim is descriptive and diagnostic.
The contribution is a diagnosis in two parts, coverage and generator size,
which one national figure then joins.

## 1.1 Research questions and scope

The thesis asks two research questions (RQs). The first objective, linking the
records, is a precondition for both and has no question of its own.

> **RQ1: Coverage and fleet composition.** How did the share of facility records
> reporting installed electrical capacity change from FY2005 to FY2024? How does
> that share compare with the share of waste handled by facilities reporting
> electricity output, and with the share of processing capacity at facilities
> reporting installed capacity? How much of the change remains among lineages
> observed in both years?

> **RQ2: Installed design and annual use.** Among facility records with valid
> generation data, how do installed electrical capacity and annual capacity
> factor differ between start-year cohorts after adjusting for scale, technology,
> and year? Under the same adjustments, how much of each cohort's difference in
> gross MWh/t is accounted for by generator size, capacity factor, and
> utilization?

Put simply, RQ1 asks how far electricity recovery reaches across the whole
fleet and where its growth came from. RQ2 applies only to facilities that
process waste and generate electricity, and asks why their electricity per
tonne differs. A start-year cohort is a group of facilities that began
operating in the same period: before 1990, the 1990s, the 2000s, or 2010 and
later.

First reported generation at an existing facility is not modeled, because only
55 lineages first observed without generation later reported it.

**What the thesis finds.** The count hides the volume. In FY2024 about four in
ten facility records report a generator, but the facilities that generate
handle about eight in ten tonnes of waste (Figure 1). This does not mean that
eight in ten tonnes become electricity. It means that most waste passes through
a facility that generates. Three further findings follow. The rise in the
facility share since FY2005 came mainly from change in which facilities are in
the records, and little of it from existing facilities adding generators. Among
facilities that generate, older ones produce less electricity per tonne mainly
because their generators are smaller. In the two oldest groups the generators
are not used less. Finally, the fleet generated almost twice as much
electricity per tonne of all waste in FY2024 as in FY2005, and wider coverage
and larger generators contributed about equally.

![Figure 1. Coverage of electricity recovery at Japanese municipal incinerators, FY2005-FY2024, measured three ways. "Facilities" is the share of records reporting installed electrical capacity. "Throughput" is the share of annual waste processed at records reporting electricity output. "Capacity" is the share of processing capacity at records reporting installed electrical capacity. About four in ten records report a generator, but facilities that generate handle about eight in ten tonnes of waste. The throughput line shows waste handled at generating facilities, not waste converted to electricity.](../../figures/figure1_two_part_framework.png)

## 1.2 Significance and structure of the thesis

The work matters for research, because it studies coverage and generator
performance together while keeping each on its own sample. It matters for
practice, because it shows whether a low share of facilities also means a low
share of waste. It matters for society, because it keeps electricity recovery
in its place within the waste hierarchy. Section 5.3 returns to each point.

Section 2 reviews earlier research and identifies the gap. Section 3 describes
the data and methods. Section 4 reports the results. Section 5 discusses them,
and Section 6 concludes. The appendices give the formulas and coefficients (A),
the linking algorithm and further checks (B), and the closest studies (C).

# 2. Literature Review

## 2.1 Waste-to-energy within the waste hierarchy

Electricity recovery is one function of waste incineration, not its purpose.
Waste-to-energy (WtE) facilities dispose of waste, recover electricity or
useful heat, and produce emissions and residues at the same time. Reviews and
system studies therefore assess incineration within material-flow, life-cycle,
energy-system, and waste-hierarchy boundaries. They do not judge it by
electricity output alone (Astrup et al., 2009, 2015; Brunner & Rechberger,
2015; Lombardi et al., 2015; Münster & Meibom, 2010).

Comparative policy research places prevention, reuse, and material recycling
ahead of disposal (Sakai et al., 2011). European Union policy treats energy
recovery as one possible function of residual-waste treatment (European
Commission, 2017). More electricity recovery is therefore not the same as a
better waste system. This thesis takes the Japanese incineration fleet as given
and asks how electricity recovery is distributed within it.

## 2.2 Japan's policy and operating context

Japanese policy shapes what the facility records can show in four ways. First,
annual throughput partly reflects local choices that the workbooks do not
record. Local measures such as charging households for each bag of waste reduce
the quantity of residual waste before it reaches an incinerator (Sakai et al.,
2008).

Second, energy policy changed after the Fukushima Daiichi accident in March
2011. The feed-in tariff (FIT) began in July 2012 (Agency for Natural Resources
and Energy, 2017) and bought surplus electricity from waste incineration (Japan
Environmental Sanitation Center, 2014; Sasao, 2018). In FY2014 the Ministry
also subsidized high-efficiency waste-heat recovery, although only private
operators were eligible (Ministry of the Environment Japan, 2014). The
workbooks do not record which facilities received grant support or FIT
accreditation, so the thesis does not estimate a Fukushima or FIT effect.

Third, facility scale has been a policy target since 1997. In that year the
Ministry of Health and Welfare asked every prefecture to group municipalities
into blocks able to run continuous incinerators of 300 t/day or more, with 100
t/day as the minimum. The main aim was to cut dioxin emissions (Ministry of
Health and Welfare Japan, 1997). The Ministry of the Environment renewed the
policy in 2019. It reported that incinerators fell from 1,769 in FY1998 to
1,120 in FY2016, while average capacity rose from 109 to 161 t/day (Ministry of
the Environment Japan, 2019). Consolidation is a likely contributor to the
fleet turnover examined in RQ1, but the thesis treats it as context and does
not estimate its effect.

Fourth, design standards rose, and they rise with scale. The Ministry's manual
ties grant support to a minimum power-generation efficiency that rises with
facility size, because smaller turbine generators are less efficient. The
minimum rises from 12% at 100 t/day or less to 25% above 1,800 t/day (Ministry
of the Environment Japan, 2018). The manual also notes that hotter,
higher-pressure steam became increasingly common after about 2000, a change
expected to raise generation efficiency by 1.5-2.5 percentage points. Uno
(2015) reports the result for the fleet: average generation efficiency across
all facilities was about 11.9%, while facilities due for completion in the
following five years averaged 20% or more when weighted by capacity.

Scale is nevertheless not a fixed threshold. Arai (2015) describes facilities
of about 100 t/day or less reaching 10-19% efficiency in projects built or
planned between 2013 and 2016. Yoshida et al. (2018) likewise identify
technically possible recovery options for a small Japanese facility.

Other research on Japanese incineration covers heat supply and its local limits
(Tabata & Tsai, 2016), planning across an urban waste-management network (Sun
et al., 2018), and long-run decarbonization scenarios (Yamada et al., 2023).
Together these sources lead to an expectation: newer facilities should have
larger generators relative to their processing capacity, because a higher
efficiency standard means more electricity to generate from each tonne. RQ2
examines whether cohorts differ there or in how fully the generators are used.

## 2.3 Measuring coverage, performance, and efficiency

The national records support a measure of gross output per tonne, not a measure
of efficiency. Studies use the word *efficiency* for different quantities.
Reviews of thermal treatment compare technologies by electrical, thermal, or
combined energy performance (Astrup et al., 2015; Lombardi et al., 2015). The
European Union's R1 formula, which tests whether an incinerator counts as
energy recovery, uses a defined accounting boundary (Grosso et al., 2010).
Benchmarking studies instead estimate technical or revenue efficiency relative
to peer facilities (Chen et al., 2012; Yeh, 2020). These quantities are not
interchangeable.

The Ministry workbooks report installed electrical capacity, annual gross
electricity generation, processing capacity, and annual throughput. They do not
give a complete and consistent series for net export, internal electricity use,
useful heat, the energy content of the waste, steam conditions, operating cost,
or emissions. Gross MWh/t can therefore be observed, but it is not a
thermal-conversion efficiency.

## 2.4 Infrastructure persistence and record linkage

Incinerators last for decades, so the fleet's generating capacity may change
mainly as facilities are replaced. Research on socio-technical systems (Geels,
2004) and on carbon lock-in (Seto et al., 2016; Unruh, 2000) explains why
long-lived infrastructure and the systems around it are slow to change.
Existing energy infrastructure commits future carbon dioxide emissions for
decades if it is used until it is retired (Davis et al., 2010). This thesis
uses that literature as background and does not test it as a theory.

Research on industry dynamics offers a way to measure such change. It splits an
aggregate change into change within continuing units and the contributions of
entering and exiting units. In US manufacturing, entry and exit are a
significant source of aggregate productivity growth (Foster et al., 2001).

The Japanese fleet gives reason to expect a similar pattern. A 2014 study group
of the Japan Environmental Sanitation Center found that only about one-third of
facilities of 100-300 t/day, the most common size, generated electricity.
Facilities under 100 t/day, about half of all incinerators, hardly generated at
all (Japan Environmental Sanitation Center, 2014). Where generation is
concentrated in large facilities and consolidation removes small ones, coverage
can rise through turnover with little change inside continuing facilities.

Whether it did can only be answered by following the same facilities across
years, and how facilities are identified affects the answer. Mistaking a
national recoding for replacement would show openings and closures that did not
happen.

Record-linkage research treats this risk formally. In the probabilistic
framework of Fellegi and Sunter (1969), each pair of records is classed as a
link, a non-link, or a possible link. Linkage errors can enter an analysis as
missing data, measurement error, or an unrepresentative sample, and so bias its
results (Doidge & Harron, 2019; Harron et al., 2020). No labeled training data
exist for these workbooks, so this thesis uses transparent deterministic rules.
Known difficult links are checked directly, uncertain links are flagged, and
results are re-estimated without them (Section 3.2).

## 2.5 Closest studies and how this thesis differs

Recent studies supply research logic, not a ready-made model. Cui et al. (2026)
emphasize a hierarchy among facilities, Liu et al. (2025) emphasize
effectiveness over expansion, and Han et al. (2025) place energy recovery
beside other sustainability dimensions. This thesis asks where such a hierarchy
appears in Japan. It does not rank facilities against a best-practice
benchmark, model a city energy-carbon system, or study pollutant outcomes.

Sasao (2018) is the closest precedent for repeated observations of Japanese
facilities, and relates municipal policy to energy output. Shino (2019)
decomposes gross thermal efficiency, noting that a thermal interpretation needs
calorific-value data, and also reports generation relative to waste input. This
thesis keeps the second measure, which the national records support, and
decomposes it, as index decomposition does for aggregate ratios in energy
analysis (Ang, 2004). The benchmarking studies of Chen et al. (2012) and Yeh
(2020) need fields that the records lack for most years, so this thesis uses a
separate regression for each component. Appendix Table C.1 summarizes each
study and what this thesis does differently.

## 2.6 Research gap and contribution

The literature gives strong but separate accounts, and their units and outcomes
differ. The contribution of this thesis is to connect two questions about
familiar national statistics. The first is whether a facility count shows how
much waste is covered, and whether a rise in that count reflects continuing
facilities or a changing fleet. The second is whether differences in gross
MWh/t between start-year cohorts reflect generator size or annual use.

Within the literature reviewed here, these two questions have not been
connected for Japan over FY2005-FY2024. Doing so needs lineages linked across
the coding breaks, coverage measures defined on the same records, and an exact
identity that splits gross MWh/t into its parts and joins the two answers. This
is not a claim from a systematic review. The methods themselves are not new,
and the contribution is the combined diagnosis.

# 3. Methodology

Table 1 defines the terms used in the rest of the thesis. Sections 3.2 to 3.5
explain how each is measured.

**Table 1. Key terms**

| Term | Meaning |
|:--|:--|
| Record | One facility in one fiscal year, as reported in the Ministry workbooks. There are 23,593. |
| Lineage | The records judged to describe the same continuing facility across years. There are 1,690. A lineage is an administrative link, not a verified physical site. |
| Asset episode | A stretch of a lineage with no large change in its reported configuration. There are 1,767. |
| Reports a generator | Installed electrical capacity is above zero. |
| Reports electricity output | Annual gross generation is above zero. This usually, but not always, coincides with reporting a generator. |
| Processing capacity | The waste a facility is designed to process, in tonnes per day (t/day). |
| Throughput | The waste a facility processed in a year, in tonnes. |
| Coverage | The share of the fleet with electricity recovery, measured by facilities, by throughput, or by processing capacity. |
| Generator size | Installed electrical capacity per unit of processing capacity, in kW per t/day. |
| Capacity factor | Annual generation as a share of what the generator would produce at full rating all year. |
| Utilization | Annual throughput as a share of what the facility would process at full capacity all year. |
| Gross MWh/t | Electricity generated per tonne of waste processed, before on-site use is subtracted. |
| Start-year cohort | Facilities grouped by reported start year: before 1990, 1990-1999, 2000-2009, and 2010 or later. |

## 3.1 Data source

The data come from the facility workbooks of the General Waste Treatment
Survey, which the Ministry of the Environment publishes each year (Ministry of
the Environment Japan, 2026). The workbooks are also distributed through
Japan's official statistics portal (e-Stat, n.d.). The study covers 20 fiscal
years, FY2005-FY2024. The fields used are facility and municipality
information, reported start year, processing capacity, annual throughput,
furnace and facility attributes, installed electrical capacity, and gross
electricity generated.

Appendix B.4 describes how the workbooks are read and how each file is
identified. The fields for electricity sold and sales revenue are missing for
FY2005-FY2017, which is one reason the thesis analyzes gross generation.

Reading the workbooks gives 23,599 rows. Six rows exactly duplicate another row
and are removed before linking, which leaves 23,593 records, each describing
one facility in one fiscal year. Facility age is the fiscal year minus the
reported start year. Where the reported start year is later than the fiscal
year (355 records), age is treated as missing.

## 3.2 Linking records into stable administrative lineages

The official facility codes cannot link records across the whole period. All
3,716 records in FY2010-FY2012 lack a code. FY2019 and FY2020 both have codes,
but the two years have no code in common. That break is a complete recoding;
it does not mean that the whole fleet was replaced.

The thesis therefore links records with its own procedure. A *stable
administrative lineage* is a sequence of annual records judged to describe the
same continuing facility. It does not claim that the owner, buildings, or
equipment stayed the same.

The procedure is deterministic. It standardizes names and identifiers and compares records only within the
same prefecture, using name, municipality, start year, capacity, furnace
count, facility type, and official code. It links adjacent years first and
short gaps second, and each record can be linked to only one record in another
year. When a lineage reports a large change in its configuration, the records
after the change are treated as a new asset episode.

The result is 1,690 lineages and 1,767 asset episodes. Across the FY2019-FY2020
recoding, the procedure links 1,064 pairs of adjacent-year records, equal to
97.3% of FY2019 records. Across the gap in codes, from the last coded year
before it (FY2009) to the first after it (FY2013), official codes alone match
882 facilities, while the procedure links 1,135 lineages.

Sixteen links, in 14 lineages, were accepted on strong evidence but with only a
narrow lead over the next-best candidate. Six of the 14 are in the RQ2 sample,
and the RQ2 analysis is repeated without them (Appendix B.3). Appendix B.1
gives the full algorithm, the counts from the match audit, and the automated
tests. The linkage has not yet been validated independently: a blinded packet
for a second reviewer has been prepared but not completed.

## 3.3 Samples for each research question

The two RQs use different samples, listed in Table 2. RQ1 uses every record.
RQ2 uses only records with waste throughput and electricity output that pass
the engineering checks in Section 3.5.1. All results are descriptive
associations in administrative data. They do not estimate causal effects.

**Table 2. Samples used in the analysis**

| Sample | Records | Lineages | Used for |
|:--|--:|--:|:--|
| All records | 23,593 | 1,690 | Annual coverage by facilities, throughput, and processing capacity (RQ1) |
| Records with throughput and electricity output | 6,660 | 504 | Starting point for the engineering checks |
| Records that pass the engineering checks | 6,511 | 493 | Models of generator size and capacity factor (RQ2) |

## 3.4 RQ1: coverage measures and fleet composition

RQ1 uses three coverage measures and one check. *Facility coverage* is the
share of all records that report installed electrical capacity. *Throughput
coverage* is the share of recorded waste processed at facilities that report
electricity output. *Capacity coverage* is the share of national processing
capacity at facilities that report installed electrical capacity. The check,
*active-facility coverage*, is facility coverage among records with waste
throughput in that year. Throughput coverage uses electricity output because a
facility with a generator does not necessarily generate in every year.

In the FY2024 records, 417 of 1,014 report installed electrical capacity, or
41.1%. This is slightly below the Ministry's published 41.9%. The Ministry
counts facilities at the end of the fiscal year, includes those under
construction, and excludes those built by prefectures. Its figure is quoted
only as context.

The annual percentages describe a different set of facilities each year, so a
rise does not show that continuing facilities added generators. To separate
the two, the FY2005 and FY2024 comparison is repeated for lineages observed in
both years. It is then repeated for two stricter groups: lineages that stay in
the same asset episode, and lineages observed in all 20 fiscal years. An exact
decomposition (Melitz & Polanec, 2015) splits the national change into three
parts: change within continuing lineages, records that appear, and records
that disappear. A record can appear or disappear because of reporting or
linking as well as construction or closure, so these groups are not treated as
verified openings or closures. Appendix A gives the formulas.

Two further checks use the reported start year. The first counts the appearing
lineages that report a start year within the study period, and the disappearing
lineages that had stopped processing waste by their last record. The second
compares the share of facilities that generate by start year, above and below
100 t/day, the minimum scale in the 1997 policy (Section 2.2). The start year
is one of the fields used in linking, so these checks can support a reading of
the turnover but cannot verify it.

## 3.5 RQ2: generator size, capacity factor, and utilization

### 3.5.1 Definitions and sample

RQ2 separates what is installed from how much it is used. For facility $i$ in
year $t$, $G_{it}$ is annual gross generation in megawatt-hours (MWh) and
$W_{it}$ is annual throughput in tonnes. $K_{it}$ is installed electrical
capacity in kilowatts (kW), and $C_{it}$ is processing capacity in tonnes per
day (t/day). Four ratios are defined:

\[
Y_{it}=\frac{G_{it}}{W_{it}}
\quad\text{(gross MWh/t: electricity generated per tonne)},
\]

\[
D_{it}=\frac{K_{it}}{C_{it}}
\quad\text{(generator design intensity, kW per t/day)},
\]

\[
F_{it}=\frac{G_{it}}{8.76K_{it}}
\quad\text{(annual electrical capacity factor)},
\]

and

\[
U_{it}=\frac{W_{it}}{365C_{it}}
\quad\text{(waste-processing utilization)}.
\]

The factor 8.76 converts one kW running for all 8,760 hours of a year into
MWh. Generator design intensity $D$ is called *generator size* in the rest of
the thesis, because it measures the generator against the facility's
processing capacity. The capacity factor $F$ is calculated from annual
reports instead of meter readings, so it is an approximate measure of how
fully the generator was used. The four ratios are linked by an exact identity:

\[
Y_{it}=\frac{8.76}{365}\frac{D_{it}F_{it}}{U_{it}}
=0.024\frac{D_{it}F_{it}}{U_{it}}.
\]

Gross MWh/t therefore rises with generator size and capacity factor and falls
with utilization. For example, a facility with a generator size of 14 kW per
t/day, a capacity factor of 0.6, and utilization of 0.5 generates $0.024 \times
14 \times 0.6 / 0.5 = 0.403$ MWh/t. Halving the generator size halves that
figure. If utilization halves while the capacity factor stays the same, the
figure doubles. This is arithmetic, not a physical claim: the same electricity
is divided by half the tonnes. In the records, lower utilization usually goes
with a lower capacity factor, so the two are read together. Gross MWh/t is a
combined ratio of gross output, not a measure of efficiency or of net export.

The sample for RQ2 requires installed capacity, throughput, and gross output
all above zero. A record is excluded if gross MWh/t is outside 0.01-0.80,
capacity factor outside 0.02-1.20, utilization outside 0.02-1.20, or generator
size outside 0.1-100 kW per t/day. The two upper bounds of 1.20 allow for
moderate mismatch in reporting, and only 5 retained records have a capacity
factor above 1. A reported age that is neither missing nor negative and a value
for every model variable are also required. Of the 6,660 records with
throughput and output, 149 fail at least one check, which leaves 6,511 records
in 493 lineages. Appendix B.2 explains the bounds, and Appendix Table A.2
reports results under tighter and looser ones.

### 3.5.2 Models of generator size and capacity factor

Two regression models compare start-year cohorts. The first explains installed
electrical capacity by processing capacity, start-year cohort, furnace count,
technology group, and fiscal year. Because processing capacity is held fixed,
its cohort differences are differences in generator size. The second explains
capacity factor by the same variables plus utilization, so it compares cohorts
that use the same share of their processing capacity. Both are linear
regressions (ordinary least squares) with the outcome in logarithms, so cohort
differences read as percentages. Both are fitted to all records together. Their
standard errors are clustered by lineage, which allows for repeated records
from the same facility (Wooldridge, 2010). Facilities started in 2010 or later
are the reference cohort, with which every other cohort is compared. Appendix A
gives the full specifications, with a third model of gross generation.

The start year is the year a facility reports as its start. It is not a
verified date of generator installation. Within any fiscal year, start-year
cohort and facility age carry the same information, so differences between
cohorts combine the design standards of the time, aging, and survival.

### 3.5.3 Decomposition of cohort differences

The decomposition shows how much of each cohort's difference in gross MWh/t
corresponds to each part of the identity. Four regressions use exactly the same
records and variables, with the logarithms of generator size, capacity factor,
utilization, and gross MWh/t as outcomes. Because the identity links the four
outcomes, each cohort's difference in gross MWh/t equals its generator-size
difference plus its capacity-factor difference minus its utilization
difference. This holds exactly, so the decomposition describes how a gap is
made up and cannot show that one part causes another. Appendix A gives the
regression system.

The decomposition cannot hold utilization fixed, because utilization is one of
its parts. Its capacity-factor differences are therefore not those of the
Section 3.5.2 model. Section 4.3 reports both.

Eight robustness checks repeat the decomposition with alternative samples,
bounds, and time periods (Appendix Table A.2). Appendix B.3 reports comparisons
within asset episodes and rank persistence: the correlation between a lineage's
rank within one fiscal year and its rank in the next. A final check uses the
reported heating value of the waste. It splits each cohort gap into a part from
the energy content of the waste and a part from its conversion to gross
electricity.

## 3.6 Linking the two questions

Gross electricity per tonne of *all* recorded waste, including the waste at
facilities that do not generate, joins the two questions. It equals throughput
coverage (RQ1) multiplied by gross MWh/t at the generating facilities (RQ2).
The identity in Section 3.5.1 also holds for yearly totals, so the second term
splits into generator size, capacity factor, and utilization. The change
between FY2005 and FY2024 therefore divides exactly into four factors.
Appendix A.1 gives the formula. Like the other decompositions, it shows how a
change is made up and not what caused it.

# 4. Results

Sections 4.1 and 4.2 use all records, and Section 4.3 uses the records that
pass the engineering checks (Table 2). Section 4.4 joins the two.

## 4.1 RQ1: facility counts understate the share of waste covered

Facility coverage rises from 21.6% of records in FY2005 to 41.1% in FY2024.
Facilities that generate electricity handle a much larger share of the waste:
throughput coverage rises from 60.5% to 80.1% over the same period. Capacity
coverage rises from 56.0% to 70.5%. Figure 1 shows that all three measures rise
over the long run, with year-to-year variation, and that the gap between the
facility count and the share of waste persists.

Table 3 shows FY2024 in detail by dividing the 1,014 records into four groups
that do not overlap. The 410 records with both throughput and electricity
output are 40.4% of all records but handle 80.1% of the waste. The 469 records
that process waste without generating handle the remaining 19.9%. Another 135
records report no throughput in FY2024.

**Table 3. FY2024 records by waste throughput and electricity output**

| Group | Records | Share of records | Throughput (million t) | Share of throughput |
|:--|--:|--:|--:|--:|
| Throughput and electricity output | 410 | 40.4% | 24.70 | 80.1% |
| Throughput, no electricity output | 469 | 46.3% | 6.14 | 19.9% |
| Generator reported, no throughput | 9 | 0.9% | 0 | 0.0% |
| No generator and no throughput | 126 | 12.4% | 0 | 0.0% |
| All records | 1,014 | 100.0% | 30.84 | 100.0% |

*Note.* A generator and electricity output do not always coincide. In FY2024,
417 records report a generator, which is the facility coverage of 41.1%. Nine
of them report no throughput or output, and two records report output without a
generator. The two conditions are therefore reported separately.

Counting only the 879 records with waste throughput narrows the gap between the
facility count and the share of waste but does not remove it. Among them, 408
report a generator, or 46.4%, and 410 report electricity output, or 46.6%.

## 4.2 RQ1: the rise came from change in the recorded fleet

Little of the 19.5-point rise in facility coverage comes from continuing
facilities (Table 4). Among the 732 lineages observed in both FY2005 and
FY2024, coverage rises from 29.9% to 32.1%, or 2.2 points. Two stricter groups
show the same small change: 0.9 points among lineages that stay in the same
asset episode, and 2.5 points among those observed in all 20 fiscal years. Of
the 16 generators added on net among the 732 lineages, 10 are in the 54
lineages that changed asset episode.

**Table 4. Facility coverage in FY2005 and FY2024, by group of lineages**

| Group | Count | FY2005 share (count) | FY2024 share (count) | Change (points) | Median t/day |
|:--|--:|--:|--:|--:|--:|
| All records | 1,318 / 1,014 | 21.6% (285) | 41.1% (417) | +19.5 | 80 / 120 |
| Lineages in both years | 732 | 29.9% (219) | 32.1% (235) | +2.2 | 100 / 120 |
| In both years, same asset episode | 678 | 30.5% (207) | 31.4% (213) | +0.9 | 100 / 120 |
| Lineages in all 20 fiscal years | 713 | 29.7% (212) | 32.3% (230) | +2.5 | 100 / 120 |
| Lineages in FY2005 only | 586 | 11.3% (66) | – | – | 50.5 |
| Lineages in FY2024 only | 282 | – | 64.5% (182) | – | 128 |

*Note.* Counts of lineages with a generator are in parentheses. Where a cell
holds two values, the first is for FY2005 and the second for FY2024. Median
t/day and the size shares below use the records that report a processing
capacity: all 1,318 in FY2005 and 1,009 of 1,014 in FY2024.

The lineages observed in only one of the two years differ sharply. Only 11.3%
of the 586 lineages observed in FY2005 but not FY2024 report a generator,
against 64.5% of the 282 observed in FY2024 but not FY2005. The second group is
also larger and more often runs continuously. Its median processing capacity is
128 t/day against 50.5 t/day. In it, 61.9% of lineages have a processing
capacity of 100 t/day or more and 80.9% report full continuous (24-hour)
operation. In the first group, each share is 35.3%.

An exact decomposition (Melitz & Polanec, 2015) splits the FY2005 to FY2024
rise of 19.50 points into three parts. Lineages observed in both years
contribute 2.19 points, appearing records 9.02, and disappearing records 8.29.
Disappearing records raise national coverage because few of them had a
generator, so the share among the records that remain is higher. Among the
records that report a processing capacity, the share at 100 t/day or more rose
from 44.5% to 56.9%, and the share at 300 t/day or more from 15.3% to 18.3%.
The national rise is therefore consistent with a change in the composition of
the recorded fleet.

The reported start years suggest that most of the appearing records are real
construction or rebuilding. Of the 282 lineages observed in FY2024 but not
FY2005, 234 (83.0%) report a start year of 2005 or later, including 167 of the
182 with a generator. An old facility with a broken link would usually report a
start year before 2005, as at the 732 lineages observed in both years, where
only 66 (9.0%) report 2005 or later. Of the 586 disappearing lineages, 359
(61.3%) report no throughput in their last record, against 8.9% of the earlier
records of lineages observed in both years (FY2005-FY2023).

Some links do appear to be missing. Of the other 48 appearing lineages, 33
closely match a disappearing lineage (Appendix B.3). Joining them would raise
the part from continuing lineages only from 2.19 to 2.35 points, so missed
links of this kind do not change the result. This evidence cannot separate new
sites from rebuilt ones or verify a closure.

Whether a facility generates also depends strongly on when it started
(Table 5). Among facilities of 100 t/day or more that processed waste in
FY2024, 26.8% of those started before 1990 generate, against 99.3%, or 134 of
135, of those started in 2010 or later. The older groups looked much the same
in FY2005, when 29.2% of the pre-1990 group, 47.5% of the 1990s group, and
83.3% of the 2000s group generated. Few existing facilities changed. Of the 152
lineages of this size that processed waste without generating in FY2005 and
still operated in FY2024, only 22 generate in FY2024. Below 100 t/day the
average for new facilities hides a split. Among those started in 2010 or later,
24 of 27 at 70-99 t/day generate, against 2 of 64 below 70 t/day.

**Table 5. Records with waste throughput in FY2024, by processing capacity and start year**

| Processing capacity | Start year | Records | Records that generate | Share that generate | Waste without generation (million t) | As share of all waste |
|:--|:--|--:|--:|--:|--:|--:|
| Under 100 t/day | Before 1990 | 47 | 1 | 2.1% | 0.43 | 1.4% |
| | 1990-1999 | 145 | 2 | 1.4% | 0.94 | 3.1% |
| | 2000-2009 | 62 | 7 | 11.3% | 0.50 | 1.6% |
| | 2010 or later | 91 | 26 | 28.6% | 0.44 | 1.4% |
| 100 t/day or more | Before 1990 | 82 | 22 | 26.8% | 1.50 | 4.9% |
| | 1990-1999 | 185 | 100 | 54.1% | 2.03 | 6.6% |
| | 2000-2009 | 132 | 118 | 89.4% | 0.28 | 0.9% |
| | 2010 or later | 135 | 134 | 99.3% | 0.02 | 0.1% |
| All records with throughput | | 879 | 410 | 46.6% | 6.14 | 19.9% |

*Note.* Parts may not add to totals because of rounding.

More than half of the waste processed without generation goes through older
facilities of 100 t/day or more. The 145 such facilities that started before
2000 processed 3.53 million tonnes. That is 57.5% of the waste without
generation and 11.4% of all waste. Most of them are not large: 111 of the 145
are below 200 t/day.

## 4.3 RQ2: cohorts differ mainly in generator size

The RQ2 sample has 6,511 records from 493 lineages. The cohorts are observed
over different years. The pre-1990 cohort falls from 66 records in FY2005 to 22
in FY2024, and the 2010-or-later cohort grows from 7 records in FY2010 to 156
in FY2024 (Appendix Table A.4).

Start-year cohorts differ much more in generator size than in capacity factor
(Table 6). Median generator size rises from 5.33 kW per t/day for facilities
started before 1990 to 20.59 for those started in 2010 or later. Median gross
MWh/t rises in parallel, from 0.145 to 0.475. Median capacity factor varies
much less and shows no steady trend: it is lowest in the 2000s cohort (0.561)
and highest in the newest (0.664). Median utilization is lower in each older
cohort.

**Table 6. Medians in the RQ2 sample by start-year cohort**

| Cohort | Records | Generator size (kW per t/day) | Capacity factor | Utilization | Gross MWh/t |
|:--|--:|--:|--:|--:|--:|
| Before 1990 | 869 | 5.33 | 0.619 | 0.536 | 0.145 |
| 1990-1999 | 2,051 | 10.83 | 0.625 | 0.576 | 0.283 |
| 2000-2009 | 2,443 | 15.83 | 0.561 | 0.619 | 0.348 |
| 2010 or later | 1,148 | 20.59 | 0.664 | 0.684 | 0.475 |
| All cohorts | 6,511 | 14.0 | 0.607 | 0.609 | 0.327 |

The regression models confirm the pattern. They compare each cohort with the
2010-or-later cohort and adjust for processing capacity, technology, furnace
count, and fiscal year. Generator size is 79.1% lower for facilities started
before 1990 (95% confidence interval, CI, 75.3%-82.3% lower), 58.6% lower for
1990-1999 (53.2%-63.5%), and 23.5% lower for 2000-2009 (16.7%-29.6%). Installed
electrical capacity also rises more than in proportion to processing capacity.
A facility with 1% more processing capacity has about 1.5% more installed
electrical capacity (elasticity 1.532, 95% CI 1.447-1.617).

Capacity factor needs more care, because the size of the difference depends on
what is held fixed. Two things move it in opposite directions. Capacity factor
is output divided by what the generator would produce at full rating, so for
the same output a smaller generator has a higher capacity factor. Lower
utilization, on the other hand, goes with a lower capacity factor. The older
cohorts have both smaller generators and lower utilization (Table 6). Table 7
therefore sets three comparisons side by side.

**Table 7. Capacity factor by start-year cohort under three comparisons**

| Cohort | Median capacity factor | Same processing capacity, technology, and year | Also the same utilization |
|:--|--:|--:|--:|
| Before 1990 | 0.619 | +1.6% (-6.9% to +10.8%) | +35.3% (+24.6% to +46.8%) |
| 1990-1999 | 0.625 | +2.1% (-5.0% to +9.6%) | +22.0% (+14.4% to +30.0%) |
| 2000-2009 | 0.561 | -9.0% (-14.3% to -3.3%) | +1.5% (-4.1% to +7.4%) |
| 2010 or later | 0.664 | reference | reference |

*Note.* The last two columns are percentage differences from the 2010-or-later
cohort, with 95% CIs in parentheses, calculated from unrounded estimates. Both
come from regressions of log capacity factor on start-year cohort, processing
capacity, technology, furnace count, and fiscal year. The last column adds
utilization (Appendix Table A.1).

The medians are lower in every older cohort, but they do not compare like with
like, because the cohorts differ in facility size, technology, and the years in
which they are observed. The middle column removes those differences. The two
oldest cohorts are then within about 2% of the newest, and both CIs include
zero. The 2000s cohort is 9.0% lower. The last column also holds utilization
fixed. Capacity factors are then 35.3% and 22.0% higher in the two oldest
cohorts, and the 2000s cohort no longer differs clearly. The two columns differ
because the older cohorts run at lower utilization, which goes with a lower
capacity factor. In the two oldest cohorts that roughly offsets the higher
capacity factor of a smaller generator.

The answer to RQ2 on capacity factor is therefore that the two oldest cohorts'
generators are not used less than those of the newest cohort under either
adjusted comparison. The 2000s cohort's generators are used somewhat less
unless utilization is held fixed. In every older cohort and under both
comparisons, the capacity-factor difference is smaller than the generator-size
difference. The higher values at equal utilization partly reflect the smaller
generators and do not by themselves show better operation.

The decomposition puts the three parts together (Table 8). Each part is a
difference in logarithms from the 2010-or-later cohort, with processing
capacity, technology, and year held fixed. The utilization column is shown with
its sign reversed, because higher utilization lowers gross MWh/t, so the three
columns sum exactly to the total gap before rounding. The generator-size column
is the result above in different units: a log difference of -1.565 is 79.1%
lower. The capacity-factor column is the middle column of Table 7 in
logarithms.

**Table 8. Decomposition of cohort differences in log gross MWh/t**

| Cohort | Generator size | Capacity factor | Utilization (sign reversed) | Total gap | Total gap in percent |
|:--|--:|--:|--:|--:|--:|
| Before 1990 | -1.565 | +0.016 | +0.299 | -1.250 | 71.3% lower |
| 1990-1999 | -0.883 | +0.020 | +0.172 | -0.690 | 49.8% lower |
| 2000-2009 | -0.267 | -0.094 | +0.089 | -0.272 | 23.8% lower |

Generator size is the largest part of the gap for every older cohort. For the
pre-1990 and 1990s cohorts it is larger than the whole gap, at 125% and 128% of
the total, because utilization works in the opposite direction. Older cohorts
run at lower utilization. As arithmetic, the same generator output divided by
fewer tonnes gives more MWh per tonne, which offsets part of their
generator-size gap. In these two cohorts the capacity-factor part is near zero.
For the 2000s cohort, generator size is 98% of the gap, and its lower capacity
factor (-0.094) and lower utilization (shown as +0.089) nearly cancel. Figure 2
shows the model results and the decomposition together.

![Figure 2. Differences between start-year cohorts in the 6,511 records from 493 lineages that pass the engineering checks. Older cohorts have smaller generators, by 23.5% to 79.1% (Panel A), and generator size is the largest part of each gap in gross MWh/t (Panel C). Panel A shows adjusted percentage differences from the 2010-or-later cohort in installed electrical capacity at the same processing capacity, which is generator size. Panel B shows the same for capacity factor at equal utilization. Panel C splits each cohort's difference in log gross MWh/t into generator size, capacity factor, and utilization, and the short vertical mark is the total gap. Its capacity-factor part does not hold utilization fixed, so it differs from Panel B (Table 7). Utilization is shown with its sign reversed, as in Table 8, and a log difference of -0.69 is a halving. Bars are 95% confidence intervals clustered by lineage. For the same output a smaller generator has a higher capacity factor, so the higher values in Panel B do not by themselves show better operation.](../../figures/thesis_cohort_components.png)

The ordering holds in all eight robustness checks: generator size is the
largest part of every gap (Appendix Table A.2). The gaps are also not explained
by the energy content of the waste. On the 5,806 records with a plausible
reported heating value, each gap splits exactly into a heating-value part and a
part from the conversion of that energy to gross electricity. The heating-value
parts are -0.050, 0.003, and -0.015, which are small beside the total gaps on
those records (Appendix Table A.3).

Two further checks bear on what the cohort gaps mean. First, generator size
hardly changes within a lineage. The correlation between a lineage's rank in
one year and its rank in the next is 0.995 for generator size, against 0.873
for capacity factor (Appendix B.3). Installed capacity is also a rated figure,
which does not fall as equipment wears. The generator-size gap between cohorts
is therefore unlikely to reflect aging. Second, the pre-1990 cohort shrinks
over the period, so survival could matter. Keeping only the 401 lineages still
in the sample in FY2024 leaves the gaps almost unchanged, at -1.21, -0.70, and
-0.27 (Appendix Table A.2). The check cannot cover facilities that left the
records before FY2005.

## 4.4 Both questions: electricity per tonne of all waste almost doubled

The two answers meet in one national figure. In FY2005 the fleet generated
0.171 MWh for every tonne of recorded waste, including the waste at facilities
that do not generate. In FY2024 it generated 0.338 MWh, almost twice as much.
Gross generation rose by 53%, from 6.8 to 10.4 million MWh, while recorded
waste fell by more than a fifth, from 39.8 to 30.8 million tonnes. The
generation figures use the records that pass the checks of Section 3.5.1, and
the waste figures use all records. Table 9 divides the rise into its four
factors.

**Table 9. Gross electricity per tonne of all recorded waste, and the factors that make up its rise**

| Factor | FY2005 | FY2024 | Ratio | Share of the rise |
|:--|--:|--:|--:|--:|
| Throughput coverage | 59.4% | 79.7% | 1.34 | 43.1% |
| Generator size (kW per t/day) | 13.90 | 18.42 | 1.33 | 41.3% |
| Capacity factor | 0.556 | 0.533 | 0.96 | -6.1% |
| Utilization (ratio inverted) | 0.643 | 0.555 | 1.16 | 21.7% |
| Gross MWh per tonne of all waste | 0.171 | 0.338 | 1.98 | 100.0% |

*Note.* Each value is calculated from totals over the generating records whose
gross MWh/t and capacity factor are within the Section 3.5.1 bounds: 267 in
FY2005 and 404 in FY2024. Coverage is therefore slightly below the 60.5% and
80.1% of Section 4.1. The four ratios multiply to the total before rounding.
Capacity factor is output relative to the maximum output of the generators, and
utilization is waste handled relative to processing capacity. The utilization
ratio is inverted because lower utilization raises MWh per tonne. The share of
the rise is each factor's part of the change in logarithms.

Wider coverage and larger generators are the two main factors, and they
contribute about equally. Coverage multiplies the national figure by 1.34 and
generator size by 1.33, and together they make up 84% of the rise. Lower
utilization adds 22%. With the same generator size and capacity factor,
handling less waste relative to processing capacity means more electricity per
tonne. Utilization fell because processing capacity at the generating
facilities grew by 21% while the waste they handled grew by 4%. Fuller use of
the generators did not add to the rise, because the capacity factor is slightly
lower in FY2024. These shares do not depend on the two end years alone. With
three-year averages at each end, coverage is 41.6% of the rise, generator size
40.2%, utilization 18.0%, and capacity factor 0.2% (Appendix B.3).

Both main factors rose mostly through a changing fleet. The method of
Section 4.2 attributes 67% of the rise in throughput coverage and 70% of the
rise in generator size to appearing and disappearing records. For the national
figure as a whole the share is 55%, and the lineages observed in both years
supply the other 45%. Records observed only in FY2005 generated 0.107 MWh per
tonne of waste, against 0.460 for those observed only in FY2024. The lineages
observed in both years rose from 0.202 to 0.277, mainly because their waste
fell by 24% while their generation rose by 5%.

# 5. Discussion

## 5.1 Answers to the research questions

**RQ1: coverage depends on what is counted, and it rose with a changing
fleet.** About four in ten facility records report a generator, but the
facilities that generate handle about eight in ten tonnes. A low facility share
therefore does not mean that electricity recovery reaches little of the waste.
The 19.5-point rise since FY2005 also does not mean that many existing
facilities added generators. Appearing and disappearing records supply 17.3 of
the 19.5 points. Most of the appearing records with a generator report a start
year inside the period, which is consistent with generators arriving with new
or rebuilt facilities.

**RQ2: cohorts differ in what is installed more than in how it is used.** Older
cohorts generate less per tonne mainly because their generators are 23.5% to
79.1% smaller after adjustment. The generators of the two oldest cohorts are
not used less than those of the newest. Gross MWh/t should therefore not be
read as a single score of operating efficiency. Newer facilities may still be
more efficient, because a larger generator for the same waste can reflect a
more efficient design. These data cannot separate the two.

**Together, the two answers account for most of one change.** Electricity per
tonne of all waste almost doubled. A larger share of a shrinking waste stream
went to generating facilities, and those facilities had larger generators. The
two changes contributed about equally (Table 9). Fuller use of the generators
contributed little. Both main factors rose mostly through appearing and
disappearing records, which points to what is built more than to how it is run.
The facilities observed in both years supply 45% of the national rise, mainly
because they handled less waste. The split is descriptive, not causal.

## 5.2 Relation to prior research

The coverage findings place Japan within a size hierarchy that recent studies
have documented elsewhere. Cui et al. (2026) sort 975 Chinese facilities with
2,151 incinerators into three efficiency tiers and find that 38% of facilities
operate only for disposal. Energy efficiency, counting both electricity and
heat, is about 36% higher in super-large incinerators (over 750 t/day) than in
small ones (under 300 t/day). The Japanese counterpart is in coverage. Sasao
(2018) likewise finds that processing capacity raises both heat and electricity
output at Japanese incinerators, and that 24-hour operation raises electricity
output. The hierarchy therefore runs from how efficiently large facilities
recover energy to whether small ones recover electricity at all.

Liu et al. (2025) show for China that expanding capacity reduced emissions
relative to landfill but left facilities carbon-intensive, because plastic
content in waste has grown and efficiency gains have been limited. Japan
followed a different path. Recorded waste fell by more than a fifth between
FY2005 and FY2024, while gross electricity per tonne of all waste almost
doubled (Section 4.4).

Japanese consolidation policy is a plausible explanation for the turnover in
the records. The notices reviewed in Section 2.2 promoted continuous facilities
of 300 t/day or more, with 100 t/day as the minimum (Ministry of Health and
Welfare Japan, 1997; Ministry of the Environment Japan, 2019). A further notice
in 2024 reports a fall to 1,016 incinerators by FY2022. About 60% of facilities
were then at 100 t/day or more, and average capacity was 172 t/day (Ministry of
the Environment Japan, 2024).

The groups in Table 4 match this direction. Small facilities without generators
left the records and larger ones with generators appeared, which is what the
replacement of small facilities by larger ones would produce. The movement is
toward the 100 t/day minimum more than the 300 t/day target, because the share
of records at 300 t/day or more rose by only three points. The records do not
show which facilities were merged or replaced, so the thesis treats
consolidation as a consistent explanation and not as an estimated effect.

The RQ2 findings agree with the closest Japanese evidence on electricity
generated per tonne and extend it to the whole fleet. Shino (2019) examines 22
incinerators in Tokyo's special wards over FY2012-FY2017. That study shows that
electricity generated per tonne can be measured precisely, while gross thermal
efficiency depends on uncertain calorific values. There, three incinerator
replacements raised overall gross thermal efficiency from 0.145 to 0.155, an
increase of 6.9%.

The national pattern points the same way. Appearing and disappearing records
supply more than half of the rise in electricity per tonne of all waste, and
the capacity factor did not rise (Section 4.4). Rising design standards
(Section 2.2) would predict this pattern.

The persistence of generator size connects these findings to the lock-in
literature (Seto et al., 2016; Unruh, 2000). Generator size is the most stable
part in the data (Section 4.3). The 2024 notice makes the same point about the
future. Facilities built now may operate until about 2050, so they should allow
for future technologies such as carbon capture, utilization and storage
(Ministry of the Environment Japan, 2024).

## 5.3 Implications for research, practice, and society

The main implication concerns timing. Generators rarely appear at continuing
facilities, almost every facility of 100 t/day or more started since 2010 has
one in use, and generator size hardly changes once a facility is running. In an
incineration-heavy system, whether a facility generates, and with how large a
generator, therefore appears to be settled mainly when it is built or rebuilt.
This reading rests on descriptive evidence and is not a tested effect.

**For research.** Coverage and generator performance can be studied together
while their samples are kept apart, and one identity joins the answers. Linking
facility records across coding breaks is part of that research design.

**For practice.** Monitoring should report facility, throughput, and capacity
coverage together. The Ministry's headline count, 41.9% of incinerators with
power-generation equipment, could be published alongside throughput coverage.
In FY2024 the 469 facilities that processed waste without generating handled
6.14 million tonnes, or 19.9% of recorded waste. That is the most that wider
coverage could reach, not an estimate of what is feasible. More than half of it
goes through the 145 non-generating facilities of 100 t/day or more that
started before 2000 (Table 5). They are at least 25 years old, so generation
could be considered when their renewal or merger is planned. The records do not
show which of them will be rebuilt, merged, or closed. Prefectural
consolidation plans, which target continuous facilities of 300 t/day or more,
could be monitored with the same three measures. Generating facilities should
be compared at the same generator size and start-year cohort before a
difference in gross MWh/t is read as an operating gap.

These implications are diagnostic and do not rank projects. Whether a
municipality should build, replace, coordinate, maintain, or retire a facility
also depends on capital costs, waste-supply agreements, grid and on-site use,
heat demand, and emissions controls.

**For society.** Recovering electricity can reduce wasted combustion heat, but
it does not make waste prevention, reuse, and recycling unnecessary. Clear
measurement keeps a high throughput coverage from being presented as proof that
the system is environmentally optimal.

## 5.4 Limitations and future research

The limitations are given in order of their importance for the findings.

**The lineages are inferred.** No registry of physical sites verifies
ownership, construction, or closure, so a record that appears or disappears is
not treated as a verified opening or closure. A facility rebuilt under a new
name or start year may be linked as a new lineage, so part of the appearing and
disappearing records may be rebuilding on an existing site. The early years of
the study period also overlap the nationwide wave of municipal mergers known as
the Heisei mergers. These changed municipality codes and names, so matching on
municipality may miss or misassign some links in merged areas. A blinded packet
for a second reviewer has been prepared, but the review has not been completed,
so the linkage has not been validated independently. The reported start years
support the reading of the turnover (Section 4.2), but they come from the same
records. A search for missed links finds 33 likely cases, which would change
the results little (Appendix B.3). This limitation applies to the split of the
rise in coverage. It does not apply to the annual coverage figures, which use
no linking.

**Start-year cohorts combine design, aging, and survival.** The reported start
year is not an equipment date. It can reflect original design, later equipment,
reporting practice, waste, and municipal context together. The 2010-or-later
cohort also enters the data only from FY2010, while older cohorts span more of
the study period and the pre-1990 cohort shrinks from 66 records to 22
(Appendix Table A.4). Fiscal-year indicators allow comparison within the years
where cohorts overlap, but they cannot remove selective survival (which also
affects Table 5), unrecorded replacement, or cohort-specific reporting. The
adjusted differences are therefore not measures of physical depreciation or of
technology effects.

**The results are descriptive.** Throughput, capacity factor, maintenance, and
output are determined together within a year, and the control variables do not
change that. The models and the decomposition describe administrative data.
They do not estimate causal effects.

**The generation data are gross.** Gross generation is not net export. On-site
use and useful heat are incompletely reported, and reported capacity may differ
from available capacity. Gross MWh/t is not the European Union R1
energy-efficiency indicator (Grosso et al., 2010). It is also not a life-cycle
or economic measure. A heating value in the plausible range is reported for
5,806 of the 6,511 records. Its measurement basis is not documented, so the
thesis uses it only for the check in Section 4.3 and does not report a thermal
efficiency. The engineering checks remove 149 records, and they may exclude
unusual valid cases or keep errors that look plausible.

**The source versions are not dated.** The 20 workbooks are identified by file
checksum, but their download dates and the publisher's revision history were
not recorded. Future work should archive both.

Future research has three priorities. First, commissioning, procurement, or
equipment records should be used to verify the lineages and to separate
physical openings and closures from changes in the records. Second, records of
net export, on-site use, useful heat, outages, costs, and waste composition
are needed to describe project and operating performance. Third, causal
evaluation of the FIT, subsidies, retrofits, or replacement should wait until
policy exposure and credible comparison groups are observed.

# 6. Conclusion

Japan's municipal incineration fleet looks different depending on what is
measured. The facility count hides the volume. In FY2024, 41.1% of records
report a generator, yet facilities that generate electricity handle 80.1% of
throughput, and facilities with a generator hold 70.5% of processing capacity.
The other 19.9% of waste is processed with no electricity recovery. That is the
most that wider coverage could reach, and more than half of it goes through
older facilities of 100 t/day or more.

Three further findings describe how the fleet reached this point. First,
facility coverage rose by 19.5 points from FY2005, but by only 2.2 points among
lineages observed in both years. Most of the rise therefore came from a change
in the recorded fleet. Second, among the facilities that generate, older
start-year cohorts have generators 23.5% to 79.1% smaller after adjustment.
Generator size is the largest part of every older cohort's gap in gross MWh/t,
and the two oldest cohorts do not use their generators less. Third, electricity
per tonne of all waste almost doubled, and wider coverage and larger generators
account for about equal parts of the rise.

Together the findings suggest that whether a facility generates, and with how
large a generator, is settled mainly when it is built or rebuilt. Plans for
replacement and consolidation are therefore where electricity recovery is most
likely to change. Because the facility count hides the volume, monitoring
should report coverage by facilities, by throughput, and by capacity together.
The contribution is this combined diagnosis: it links records into lineages
before comparing facilities over time, separates the facility count from the
waste covered, and separates what is installed from how much it is used. One
national figure joins the two. None of these associations is causal.

The next steps are to verify appearing and disappearing records against
commissioning and closure records, and to add data on net export, useful heat,
and cost.

# Acknowledgements

The author thanks Prof. Han Ji for supervision and critical feedback during the
development of this thesis.

# Research Transparency

## Data and ethics

This study uses publicly released administrative facility data and does not
involve human participants, animal subjects, or private personal data.

## Data availability

The facility-level source data are derived from the Ministry of the Environment
Japan General Waste Treatment Survey, which is publicly released by the
Ministry and e-Stat. e-Stat permits reuse and modification with source citation
under terms compatible with Creative Commons Attribution 4.0. The thesis itself
contains the data definitions, sample construction, model equations, principal
estimates, robustness summaries, and interpretive limitations needed to assess
its argument. Analysis code and derived tables are available from the author on
request.

## Use of generative artificial intelligence (AI) and AI-assisted technologies

During the preparation of this thesis, the author used OpenAI Codex and
Anthropic Claude for language revision, thesis organization, and assistance
with code development and review. The author executed the analyses, inspected
the source data and generated outputs, independently checked the reported
results, reviewed and edited all AI-assisted material, and takes full
responsibility for the content. These tools were not used as authors and did not
replace author judgment or accountability.

# References

Agency for Natural Resources and Energy. (2017). *FY2016 annual report on
energy: Outline*. Ministry of Economy, Trade and Industry.
https://www.enecho.meti.go.jp/en/category/whitepaper/pdf/2017_outline.pdf

Ang, B. W. (2004). Decomposition analysis for policymaking in energy: Which is
the preferred method? *Energy Policy*, *32*(9), 1131-1139.
https://doi.org/10.1016/S0301-4215(03)00076-4

Arai, K. (2015). Shichōson tō no gomi shōkyaku shisetsu no seibi, un'ei no dōkō
[Trends in the development of municipal incineration plants]. *Material Cycles and Waste Management Research*, *26*(2), 136-143.
https://doi.org/10.3985/mcwmr.26.136

Astrup, T., Møller, J., & Fruergaard, T. (2009). Incineration and
co-combustion of waste: Accounting of greenhouse gases and global warming
contributions. *Waste Management & Research*, *27*(8), 789-799.
https://doi.org/10.1177/0734242X09343774

Astrup, T. F., Tonini, D., Turconi, R., & Boldrin, A. (2015). Life cycle
assessment of thermal waste-to-energy technologies: Review and recommendations.
*Waste Management*, *37*, 104-115.
https://doi.org/10.1016/j.wasman.2014.06.011

Brunner, P. H., & Rechberger, H. (2015). Waste to energy - key element for
sustainable waste management. *Waste Management*, *37*, 3-12.
https://doi.org/10.1016/j.wasman.2014.02.003

Chen, P.-C., Chang, C.-C., Yu, M.-M., & Hsu, S.-H. (2012). Performance
measurement for incineration plants using multi-activity network data
envelopment analysis: The case of Taiwan. *Journal of Environmental
Management*, *93*(1), 95-103. https://doi.org/10.1016/j.jenvman.2011.08.011

Cui, J., Cui, Y., Li, J., Gao, X., Wei, W., Chen, Y., Ma, W., Zhu, N., Geng,
Y., Zhao, Y., & Lou, Z. (2026). Efficiency hierarchy and optimization of waste
incineration in China to balance disposal and energy supply. *Nature
Communications*, *17*(1), Article 3069.
https://doi.org/10.1038/s41467-026-69897-w

Davis, S. J., Caldeira, K., & Matthews, H. D. (2010). Future CO2 emissions and
climate change from existing energy infrastructure. *Science*, *329*(5997),
1330-1333. https://doi.org/10.1126/science.1188566

Doidge, J. C., & Harron, K. L. (2019). Reflections on modern methods: Linkage
error bias. *International Journal of Epidemiology*, *48*(6), 2050-2060.
https://doi.org/10.1093/ije/dyz203

e-Stat. (n.d.). *Nation Survey on the State of Discharge and Treatment of
Municipal Solid Waste* (Statistics code 00650101). Portal Site of Official
Statistics of Japan. Retrieved July 10, 2026, from https://www.e-stat.go.jp/en/statistics/00650101

European Commission. (2017). *The role of waste-to-energy in the circular
economy* (COM(2017) 34 final). European Commission.
https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52017DC0034

Fellegi, I. P., & Sunter, A. B. (1969). A theory for record linkage. *Journal
of the American Statistical Association*, *64*(328), 1183-1210.
https://doi.org/10.1080/01621459.1969.10501049

Foster, L., Haltiwanger, J. C., & Krizan, C. J. (2001). Aggregate productivity
growth: Lessons from microeconomic evidence. In C. R. Hulten, E. R. Dean, & M.
J. Harper (Eds.), *New developments in productivity analysis* (pp. 303-372).
University of Chicago Press.

Geels, F. W. (2004). From sectoral systems of innovation to socio-technical
systems: Insights about dynamics and change from sociology and institutional
theory. *Research Policy*, *33*(6-7), 897-920.
https://doi.org/10.1016/j.respol.2004.01.015

Grosso, M., Motta, A., & Rigamonti, L. (2010). Efficiency of energy recovery
from waste incineration, in the light of the new Waste Framework Directive.
*Waste Management*, *30*(7), 1238-1243.
https://doi.org/10.1016/j.wasman.2010.02.036

Han, Q.-l., Liu, H.-q., Gong, Y.-y., Tao, J.-y., Sun, Y.-n., Wei, G.-x., Zhu,
Y.-w., & Chen, G.-y. (2025). Strengthening pollutant control and resource
recovery can enhance sustainable waste incineration in China. *Communications
Earth & Environment*, *6*(1), Article 863.
https://doi.org/10.1038/s43247-025-02859-0

Harron, K., Doidge, J. C., & Goldstein, H. (2020). Assessing data linkage
quality in cohort studies. *Annals of Human Biology*, *47*(2), 218-226.
https://doi.org/10.1080/03014460.2020.1742379

Japan Environmental Sanitation Center. (2014). *Kongo no gomi hatsuden no
arikata ni tsuite* [On the future of waste power generation]. Japan
Environmental Sanitation Center.
Retrieved October 25, 2026, from https://www.jesc.or.jp/Portals/0/images/activity/pdf/gomihatsuden_houkokusyo.pdf

Liu, B., Wang, P., Zhou, J., Guo, Y., Ma, S., Chen, W.-Q., Li, J., & Chang,
V. W.-C. (2025). Refocusing on effectiveness over expansion in urban
waste-energy-carbon development in China. *Nature Energy*, *10*(2), 215-225.
https://doi.org/10.1038/s41560-024-01683-8

Lombardi, L., Carnevale, E., & Corti, A. (2015). A review of technologies and
performances of thermal treatment systems for energy recovery from waste.
*Waste Management*, *37*, 26-44.
https://doi.org/10.1016/j.wasman.2014.11.010

Melitz, M. J., & Polanec, S. (2015). Dynamic Olley-Pakes productivity
decomposition with entry and exit. *The RAND Journal of Economics*, *46*(2),
362-375. https://doi.org/10.1111/1756-2171.12088

Ministry of Health and Welfare Japan. (1997). *Gomi shori no kōikika keikaku ni
tsuite* [On wide-area planning for municipal waste processing] (Eikan No. 173).
Retrieved October 23, 2026, from https://www.env.go.jp/recycle/waste/3r_network/7_misc/koikika.pdf

Ministry of the Environment Japan. (2014). *FY2014 waste-energy introduction
and low-carbon promotion project: Application guidelines*. Ministry of the
Environment Japan. Retrieved July 17, 2026, from https://www.env.go.jp/recycle/info/ondanka/kobo.html

Ministry of the Environment Japan. (2018). *High-efficiency waste power
generation facility development manual* (Rev. ed.). Ministry of the Environment
Japan. Retrieved October 25, 2026, from https://www.env.go.jp/content/900534340.pdf

Ministry of the Environment Japan. (2019). *Jizoku kanō na tekisei shori no
kakuho ni muketa gomi shori no kōikika oyobi gomi shori shisetsu no shūyakuka
ni tsuite* [On wide-area processing and the consolidation of waste treatment
facilities for sustainable proper treatment] (Kanjun-Tekihatsu No. 1903293).
Retrieved October 23, 2026, from https://www.env.go.jp/hourei/11/000652.html

Ministry of the Environment Japan. (2024). *Chūchōki ni okeru jizoku kanō na
tekisei shori no kakuho ni muketa gomi shori no kōikika oyobi gomi shori
shisetsu no shūyakuka ni tsuite* [On wide-area processing and the consolidation
of waste treatment facilities for sustainable proper treatment in the medium
and long term] (Kanjun-Tekihatsu No. 24032923).
Retrieved October 23, 2026, from https://www.env.go.jp/content/000228517.pdf

Ministry of the Environment Japan. (2026). *General Waste Treatment Survey
results: FY2024 municipal solid waste treatment survey*. Environmental Regeneration and Material Cycles Bureau, Ministry of the Environment Japan.
Retrieved July 10, 2026, from https://www.env.go.jp/recycle/waste_tech/ippan/

Münster, M., & Meibom, P. (2010). Long-term affected energy production of waste
to energy technologies identified by use of energy system analysis.
*Waste Management*, *30*(12), 2510-2519.
https://doi.org/10.1016/j.wasman.2010.04.015

Sakai, S., Ikematsu, T., Hirai, Y., & Yoshida, H. (2008). Unit-charging
programs for municipal solid waste in Japan. *Waste Management*, *28*(12),
2815-2825. https://doi.org/10.1016/j.wasman.2008.07.010

Sakai, S.-i., Yoshida, H., Hirai, Y., Asari, M., Takigami, H., Takahashi, S.,
Tomoda, K., Peeler, M. V., Wejchert, J., Schmid-Unterseh, T., Ravazzi Douvan,
A., Hathaway, R., Hylander, L. D., Fischer, C., Oh, G. J., Li, J., & Chi, N. K.
(2011). International comparative study of 3R and waste management policy
developments. *Journal of Material Cycles and Waste Management*, *13*(2),
86-102. https://doi.org/10.1007/s10163-011-0009-x

Sasao, T. (2018). How does municipal solid waste policy affect heat and
electricity produced by incinerators? *Detritus*, *2*, 133-141.
https://doi.org/10.31025/2611-4135/2018.13650

Seto, K. C., Davis, S. J., Mitchell, R. B., Stokes, E. C., Unruh, G., &
Ürge-Vorsatz, D. (2016). Carbon lock-in: Types, causes, and policy
implications. *Annual Review of Environment and Resources*, *41*(1), 425-452.
https://doi.org/10.1146/annurev-environ-110615-085934

Shino, Y. (2019). System analysis of MSW incinerator power generation
performance. *Journal of the Japan Society of Material Cycles and Waste
Management*, *30*, 113-121. https://doi.org/10.3985/jjsmcwm.30.113

Sun, L., Fujii, M., Tasaki, T., Dong, H., & Ohnishi, S. (2018). Improving
waste to energy rate by promoting an integrated municipal solid-waste
management system. *Resources, Conservation and Recycling*, *136*, 289-296.
https://doi.org/10.1016/j.resconrec.2018.05.005

Tabata, T., & Tsai, P. (2016). Heat supply from municipal solid waste
incineration plants in Japan: Current situation and future challenges. *Waste
Management & Research*, *34*(2), 148-155.
https://doi.org/10.1177/0734242X15617009

Uno, S. (2015). Trends in Waste-to-Energy Technologies for High Efficiency
Power Generation. *Material Cycles and Waste Management Research*, *26*(2),
114-119. https://doi.org/10.3985/mcwmr.26.114

Unruh, G. C. (2000). Understanding carbon lock-in. *Energy Policy*, *28*(12),
817-830. https://doi.org/10.1016/S0301-4215(00)00070-7

Wooldridge, J. M. (2010). *Econometric analysis of cross section and panel
data* (2nd ed.). MIT Press.

Yamada, K., Ii, R., Yamamoto, M., Ueda, H., & Sakai, S. (2023). Japan's
greenhouse gas reduction scenarios toward net zero by 2050 in the material
cycles and waste management sector. *Journal of Material Cycles and Waste
Management*, *25*(4), 1807-1823.
https://doi.org/10.1007/s10163-023-01650-7

Yeh, L.-T. (2020). Analysis of the dynamic electricity revenue inefficiencies
of Taiwan's municipal solid waste incineration plants using data envelopment
analysis. *Waste Management*, *107*, 28-35.
https://doi.org/10.1016/j.wasman.2020.03.040

Yoshida, C., Nakao, A., Yoshida, N., Yamamoto, S., & Tsurumaki, M. (2018). Evaluation of
energy recovery technology selection in small-scale waste incineration
facility: Estimation of power generation using heat balance analysis. *Journal
of Japan Society of Civil Engineers, Ser. G (Environmental Research)*, *74*(6),
II_287-II_298. https://doi.org/10.2208/jscejer.74.II_287

# Appendix A. Model coding and focal estimates

## A.1 Coverage and component formulas

This appendix gives the formal definitions behind the coverage and component analyses.

For facility coverage by installed capacity and by electricity output:

\[
P_t^{K,all}=\frac{\sum_i I_{it}^{K}}{N_t},\qquad
P_t^{K,active}=\frac{\sum_i I_{it}^{K}I_{it}^{W}}{\sum_i I_{it}^{W}},
\]

\[
P_t^{G,all}=\frac{\sum_i I_{it}^{G}}{N_t},\qquad
P_t^{G,active}=\frac{\sum_i I_{it}^{G}I_{it}^{W}}{\sum_i I_{it}^{W}}.
\]

Here \(N_t\) is the number of records in year \(t\). The indicators
\(I_{it}^{K}\), \(I_{it}^{G}\), and \(I_{it}^{W}\) equal one when record \(i\)
reports installed electrical capacity, electricity output, or waste throughput
above zero, and zero otherwise.

For throughput and capacity coverage:

\[
P_t^{throughput}=\frac{\sum_i W_{it}I_{it}^{G}}{\sum_i W_{it}},\qquad
P_t^{design}=\frac{\sum_i C_{it}I_{it}^{K}}{\sum_i C_{it}}.
\]

The national split in Section 4.4 and Appendix B.3, where *valid* marks the records
described there, is

\[
\frac{\sum_i G_{it}^{valid}}{\sum_i W_{it}}
=\left(\frac{\sum_i W_{it}^{valid}}{\sum_i W_{it}}\right)
\left(\frac{\sum_i G_{it}^{valid}}{\sum_i W_{it}^{valid}}\right).
\]

The second factor follows the Section 3.5.1 identity, with each ratio taken
over yearly totals:

\[
\frac{\sum_i G_{it}^{valid}}{\sum_i W_{it}^{valid}}=0.024\,\frac{D_tF_t}{U_t},\quad
D_t=\frac{\sum_i K_{it}^{valid}}{\sum_i C_{it}^{valid}},\quad
F_t=\frac{\sum_i G_{it}^{valid}}{8.76\sum_i K_{it}^{valid}},\quad
U_t=\frac{\sum_i W_{it}^{valid}}{365\sum_i C_{it}^{valid}}.
\]

Table 9 reports each ratio of FY2024 to FY2005. A factor's share of the rise is
the logarithm of its ratio, with the sign reversed for utilization, divided by
the logarithm of the total ratio.

The installed-capacity and capacity-factor models are

\[
\log K_{it}=\alpha_K+\mathbf{V}_{it}\boldsymbol{\beta}_K
+\beta_{KC}\log C_{it}+\mathbf{T}_{it}\boldsymbol{\eta}_K
+\lambda_t+\varepsilon_{Kit},
\]

\[
\log F_{it}=\alpha_F+\mathbf{V}_{it}\boldsymbol{\beta}_F
+\beta_{FC}\log C_{it}+\beta_U U_{it}
+\mathbf{T}_{it}\boldsymbol{\eta}_F+\lambda_t+\varepsilon_{Fit}.
\]

Here \(\mathbf{V}_{it}\) holds the start-year cohort indicators,
\(\mathbf{T}_{it}\) holds furnace count and the furnace-group and
facility-group indicators, and \(\lambda_t\) is a fiscal-year indicator.
\(\mathbf{X}_{it}\) below holds the same variables for all four regressions.

With these common variables, the component regressions satisfy

\[
\log D_{it}=\mathbf{X}_{it}\boldsymbol\gamma_D+e_{Dit},\quad
\log F_{it}=\mathbf{X}_{it}\boldsymbol\gamma_F+e_{Fit},
\]

\[
\log U_{it}=\mathbf{X}_{it}\boldsymbol\gamma_U+e_{Uit},\quad
\log Y_{it}=\mathbf{X}_{it}\boldsymbol\gamma_Y+e_{Yit},
\]

and therefore \(\gamma_Y=\gamma_D+\gamma_F-\gamma_U\) for each cohort
contrast. This is an arithmetic identity, not a causal mediation result.

The change in facility coverage between FY2005 and FY2024 is split exactly,
following Melitz and Polanec (2015). Let \(S\) be the lineages observed in both
years, \(E\) those observed only in FY2024, and \(X\) those observed only in
FY2005. Let \(P_{g,t}\) be the share of group \(g\) that reports a generator in
year \(t\), \(s_E\) the share of FY2024 records in \(E\), and \(s_X\) the share
of FY2005 records in \(X\). Then

\[
P_{2024}-P_{2005}=(P_{S,2024}-P_{S,2005})+s_E(P_{E,2024}-P_{S,2024})
+s_X(P_{S,2005}-P_{X,2005}).
\]

The three terms are the change within continuing lineages, the contribution of
appearing records, and the contribution of disappearing records.

## A.2 Engineering outcome models

The engineering models use 6,511 records from 493 lineages and
lineage-clustered standard errors. Cohort contrasts use 2010 or later as the
reference. The shared controls are log processing capacity, furnace count,
furnace group, facility group, and fiscal-year indicators. Furnace group and facility group together are the technology group of Section 3.5.2. The omitted
categories are fluidized-bed furnace, gasification/melting facility, and FY2005;
these are coding references rather than normative comparison standards. The
capacity-factor model additionally includes waste-processing utilization. The
gross-output model replaces log processing capacity with log annual throughput
and log installed capacity.

**Table A.1. Engineering model focal coefficients**

| Outcome | Term | Coefficient | Lineage-clustered SE | 95% CI | $R^2$ |
|:--|:--|--:|--:|:--|--:|
| Log installed capacity (kW) | Before 1990 cohort | -1.565 | 0.084 | -1.730 to -1.399 | 0.786 |
| Log installed capacity (kW) | 1990-1999 cohort | -0.883 | 0.063 | -1.007 to -0.758 | 0.786 |
| Log installed capacity (kW) | 2000-2009 cohort | -0.267 | 0.043 | -0.352 to -0.183 | 0.786 |
| Log installed capacity (kW) | Log processing capacity | 1.532 | 0.044 | 1.447 to 1.617 | 0.786 |
| Log electrical capacity factor | Before 1990 cohort | 0.302 | 0.042 | 0.220 to 0.384 | 0.339 |
| Log electrical capacity factor | 1990-1999 cohort | 0.198 | 0.032 | 0.135 to 0.262 | 0.339 |
| Log electrical capacity factor | 2000-2009 cohort | 0.015 | 0.029 | -0.042 to 0.072 | 0.339 |
| Log electrical capacity factor | Log processing capacity | -0.116 | 0.024 | -0.162 to -0.070 | 0.339 |
| Log electrical capacity factor | Waste-processing utilization | 1.695 | 0.126 | 1.448 to 1.942 | 0.339 |
| Log gross generation (MWh) | Log annual throughput | 0.638 | 0.052 | 0.536 to 0.740 | 0.914 |
| Log gross generation (MWh) | Log installed capacity | 0.576 | 0.038 | 0.502 to 0.650 | 0.914 |

Table A.1 reports the focal coefficients of the two Section 3.5.2 models and of a
third model of gross generation. The decomposition's coefficients are in Tables 7 and 8.
Furnace-group, facility-group, furnace-count, fiscal-year, and intercept
coefficients are nuisance adjustments rather than results of this thesis. Section 3.5 defines the models and variables. Percentages in the main text are calculated from unrounded coefficients, so converting the rounded values in Table A.1 can differ in the last digit.

## A.3 Checks on the cohort gaps

Table A.2 repeats the decomposition of Table 8 under eight checks. Each cell
gives the total gap from the 2010-or-later cohort and, in parentheses, the
generator-size part. The checks split the study period, weight each lineage
equally, drop the lineages with a narrow-margin link, drop the lineages whose
cohort changes, keep only the lineages still in the sample in FY2024, and apply
the conservative and broad bounds of Appendix B.2. Generator size is the largest part in every row. The capacity-factor and utilization parts are not printed; in every row each is smaller in size than the generator-size part. The gaps are smaller in FY2005-FY2014, when the
2010-or-later cohort has only 102 records.

**Table A.2. Cohort gaps in log gross MWh/t under each check, with the generator-size part in parentheses**

| Check | Records | Lineages | Before 1990 | 1990-1999 | 2000-2009 |
|:--|--:|--:|:--|:--|:--|
| Primary sample | 6,511 | 493 | -1.25 (-1.56) | -0.69 (-0.88) | -0.27 (-0.27) |
| FY2005-FY2014 only | 2,882 | 356 | -1.07 (-1.35) | -0.51 (-0.69) | -0.14 (-0.11) |
| FY2015-FY2024 only | 3,629 | 444 | -1.31 (-1.64) | -0.74 (-0.93) | -0.29 (-0.29) |
| Each lineage weighted equally | 6,511 | 493 | -1.41 (-1.74) | -0.80 (-0.97) | -0.33 (-0.33) |
| Without lineages that have a narrow-margin link | 6,450 | 487 | -1.25 (-1.57) | -0.69 (-0.88) | -0.27 (-0.27) |
| Without lineages whose cohort changes | 6,291 | 479 | -1.31 (-1.62) | -0.70 (-0.88) | -0.28 (-0.27) |
| Only lineages still in the sample in FY2024 | 5,642 | 401 | -1.21 (-1.49) | -0.70 (-0.91) | -0.27 (-0.27) |
| Conservative engineering bounds | 6,432 | 490 | -1.23 (-1.55) | -0.68 (-0.87) | -0.28 (-0.27) |
| Broad engineering bounds | 6,535 | 496 | -1.25 (-1.57) | -0.69 (-0.89) | -0.27 (-0.27) |

Table A.3 uses the 5,806 records with a reported heating value between 3 and 25
megajoules per kilogram (MJ/kg). Of the 6,511 records, 102 lack it and 603
report a value outside that range. The gross thermal conversion ratio is gross
MWh/t multiplied by 3.6 and divided by the heating value in MJ/kg. The gap in
log gross MWh/t is therefore the sum of a conversion-ratio part and a
heating-value part. Heating value differs little between cohorts. The parts
change by less than 0.01 when FY2005 and FY2006 are dropped; in those years the
processing code may convert the reported values from kcal/kg. The ratio is
gross electricity over the reported energy content of the waste. It is not a
verified plant efficiency, because the heating value is self-reported and its
measurement basis is not documented.

**Table A.3. Heating value and the cohort gaps, on the 5,806 records with a plausible reported heating value**

| Cohort | Records | Median heating value (MJ/kg) | Median conversion ratio | Gap in log gross MWh/t | Conversion-ratio part | Heating-value part |
|:--|--:|--:|--:|--:|--:|--:|
| Before 1990 | 781 | 8.26 | 6.6% | -1.252 | -1.202 | -0.050 |
| 1990-1999 | 1,842 | 8.57 | 11.9% | -0.702 | -0.705 | +0.003 |
| 2000-2009 | 2,175 | 8.28 | 15.3% | -0.267 | -0.252 | -0.015 |
| 2010 or later (reference) | 1,008 | 8.50 | 19.6% | 0 | 0 | 0 |

## A.4 The RQ2 sample by cohort and year

Table A.4 counts the records in the RQ2 sample by start-year cohort, in five
fiscal years and over all 20.

**Table A.4. Records in the RQ2 sample by start-year cohort and fiscal year**

| Cohort | FY2005 | FY2010 | FY2015 | FY2020 | FY2024 | All 20 years |
|:--|--:|--:|--:|--:|--:|--:|
| Before 1990 | 66 | 55 | 41 | 28 | 22 | 869 |
| 1990-1999 | 104 | 102 | 104 | 103 | 99 | 2,051 |
| 2000-2009 | 90 | 126 | 126 | 127 | 124 | 2,443 |
| 2010 or later | 0 | 7 | 49 | 110 | 156 | 1,148 |
| All cohorts | 260 | 290 | 320 | 368 | 401 | 6,511 |

# Appendix B. Additional methods and diagnostics

## B.1 Lineage reconstruction details

This appendix documents the linking procedure summarized in Section 3.2. The algorithm is deterministic and proceeds
as follows.

1. Text and identifiers are normalized conservatively, including Unicode form,
   spacing, punctuation, and numeric-code formatting. A complete standardized
   row fingerprint identifies exact duplicate records, which are collapsed
   before matching.
2. Records are compared only within prefecture. Candidate evidence combines
   normalized facility name, municipality, reported start year,
   waste-processing capacity, furnace count, facility type, and the annual
   official code. Code agreement is supporting evidence, but contradictory name
   and configuration evidence can veto a code match.
3. Adjacent fiscal years are resolved before gaps, preventing an older history
   from winning a tie over an otherwise equivalent immediately prior record.
   Short gaps of up to four years are considered afterward. Within each
   prefecture-year problem, one-to-one global assignment prevents one prior
   record from being assigned to multiple current records.
4. Unmatched records seed new deterministic lineage IDs from canonical record
   fingerprints rather than row order. Within a lineage, a new asset episode is
   created when reported start year changes materially in either direction, a
   mature record resets to a near-zero age, or a major name and configuration
   discontinuity appears.

The result contains 1,690 stable administrative lineages and 1,767 asset
episodes, with no duplicate lineage-year and no history longer than the 20-year
study window. The match audit classifies 15,324 records as code plus exact-name
links, 274 as code with other supporting evidence, 6,204 as exact-name links
without code support, 101 as fuzzy-name links without code support, and 1,690 as
new lineage seeds.

Candidate links below the minimum score are excluded before assignment, as are
ambiguous links lacking an exact-name or official-code signal. This removes
3,092 sub-threshold and 15,308 weak ambiguous candidate edges. Sixteen accepted
links, spanning 14 lineages, still have a low current-record or prior-record
margin but retain strong evidence; every one is exposed in the identity audit.
The component analyses therefore include whole-lineage
sensitivity analyses that exclude all 14 affected lineages rather
than selectively removing individual years.

Known difficult cases are embedded as executable checks. Three pairs that must
link and three pairs that must remain separate are tested directly, including
examples from the FY2019-FY2020 recode and earlier code reuse. The procedure is
also rerun after random row permutation and after insertion of an unrelated
synthetic record in six difficult or duplicate-bearing prefectures. The
lineage/episode mapping must remain unchanged. These golden-link, separation,
permutation, and insertion tests reduce identifiable implementation risks; they
do not make record linkage certain. Any result depending on a
small number of lineages remains vulnerable to unresolved name or configuration
ambiguity. The uncertainty flag makes that vulnerability testable rather than
implicit.

A blinded clerical-review packet provides a further validation gate. Manual
review of a sample of links is an established way to assess linkage quality
(Harron et al., 2020). It contains the links around 35 of the 55
first-generation events, all 16 accepted uncertain links, all 31 gap links, 50
deterministic FY2019-FY2020 bridge links, and a stratified sample of other
accepted pairs. Match scores, algorithmic decisions, and final lineage IDs are
withheld from the reviewer-facing packet. A second reviewer records same
history, different history, indeterminate, or probable reset before the answer
key is opened and disagreements are adjudicated. The packet is generated and
archived; until independent review is completed, it is a protocol and
sensitivity resource rather than evidence of independent validation. This
limitation remains explicit throughout the analysis. Completion and
adjudication remain the principal outstanding linkage-validation step before
the reconstructed lineages are described as independently reviewed.

## B.2 Engineering plausibility bounds

These thresholds are broad plausibility screens, not engineering-performance
standards and not cut points selected to optimize the reported estimates. The
lower bounds remove zeros and near-zero ratios that are inconsistent with the
intended operating-generator-year frame. The 1.20 upper bounds for capacity
factor and waste utilization deliberately allow moderate calendar, reporting,
and denominator mismatch instead of treating 1.00 as an error-free physical
ceiling. Only 5 of 6,511 retained capacity-factor records exceed 1.00, and the
principal component conclusions remain stable under the conservative-bound
sensitivity. The wide generator-size range permits a wide range of generator sizes
while removing ratios likely driven by unit or field errors. Conservative and
broad predefined-bound sensitivities test whether the conclusions depend on
these choices; unusual valid observations may nevertheless be excluded, and
plausible-looking errors may remain.

## B.3 Additional engineering diagnostics

A specification diagnostic compares a baseline regression of $\log Y$ on
reported age, processing scale, waste utilization, heating value, technology,
and year with the same model after adding $\log D$. Both specifications use the
5,806 records that pass the engineering checks and report a heating value in the 3-25 MJ/kg
plausibility range. This is not a causal mediation design. It asks whether the coefficients on age, scale, and utilization are stable after generator size is added.

Robustness checks split the period into FY2005-FY2014 and FY2015-FY2024, give
each lineage equal total weight, and apply conservative and broad predefined
engineering bounds. Asset-episode fixed effects and exact-adjacent first
differences are used only for operating components that vary meaningfully
within an episode. Generator size is predominantly a between-asset attribute,
so within-episode change is not presented as its primary result.

In the diagnostic's baseline model without generator size, the reported-age
coefficient is -0.0349, the processing-capacity coefficient is 0.1001, and the
waste-utilization coefficient is 0.6699; all have *p*<0.001. After adding log generator size, the corresponding coefficients become -0.0020
(*p*=0.2977), -0.0092 (*p*=0.1991), and -0.0995 (*p*=0.2038). The generator-size coefficient
is 0.7532 (*p*<0.001), and model $R^2$ rises from 0.4737 to 0.8131. This is not a
causal decomposition, and the R-squared increase is partly expected because generator size is algebraically related to gross MWh/t. The diagnostic shows
that an interpretation based on age, scale, and utilization is sensitive to
whether generator size is represented; it does not independently
prove that generator size causes the cohort pattern.

Adjacent-year rank persistence is highest for generator size:
0.995 across 5,963 pairs from 470 lineages. Rank persistence for gross MWh/t is
0.961 and capacity-factor persistence is 0.873. The corresponding within-to-total
variance ratios are 0.016 for log generator size, 0.089 for log gross MWh/t, and 0.426 for log capacity factor. 

The principal component conclusions remain stable across the two ten-year
windows, lineage-equal weighting, and conservative or broad engineering bounds.
Appendix Table A.2 reports the cohort gaps under each check. For example, the
processing-scale coefficient in the generator-size model is 0.474 in
FY2005-FY2014 and 0.577 in FY2015-FY2024; it is 0.520 under conservative bounds
and 0.536 under broad bounds. Excluding every lineage with a narrow-margin link
leaves 6,450 records across 487 lineages and gives a nearly unchanged coefficient of 0.533. The value in the primary sample is 0.532, which is the installed-capacity elasticity of 1.532 minus one. Within-asset-episode models also retain a positive
association between utilization and electrical capacity factor. Those checks
strengthen the component description but do not resolve simultaneous changes in
throughput, maintenance, installed capacity, and output.

The national split in Section 4.4 uses the records with a generator,
throughput, and output whose gross MWh/t and capacity factor are inside the
Section 3.5.1 bounds. The 267 such records in FY2005 cover 59.4% of throughput,
with a throughput-weighted gross MWh/t of 0.288. The 404 in FY2024 cover 79.7%,
with 0.425. Before rounding, the products are 0.171 and 0.338 MWh per tonne of
all waste. Using every record with throughput and output instead (274 and 410)
gives 0.178 and 0.339, a ratio of 1.90. Coverage is then 43.7% of the rise,
generator size 40.0%, utilization 22.9%, and capacity factor -6.6%. Other end
years give the same two main factors. With three-year averages, FY2005-FY2007
against FY2022-FY2024, the ratio is 1.83. Starting from any single year between
FY2006 and FY2010, coverage is 40.8% to 43.0% of the rise to FY2024 and
generator size 35.1% to 39.8%. The capacity-factor part varies more, from -3.8%
to 16.4%, because the capacity factor fell between FY2005 and FY2009 and then
partly recovered. The RQ2 sample keeps 401 of the 404 records in FY2024; the
other three report a start year after FY2024.

The possible missed links in Section 4.2 pair an appearing lineage with a
disappearing one. Both are in the same prefecture and report the same start
year and furnace count. Their processing capacities are within 2%, and the
first record of one comes one to four years after the last record of the other.
The search finds 33 pairs. In 25 of them the municipality code also changed, as
a municipal merger would cause. The same search with start years shifted by two
or three years finds at most two pairs. Joining the 33 pairs gives 765 lineages
in both years, 249 appearing, and 553 disappearing. The 19.50-point rise then
splits into 2.35, 9.23, and 7.92 points. The pairs have not been reviewed, so
the main results keep the original links.

## B.4 Source workbook provenance

For each year, the processing code reads the first sheet of the workbook and finds the header among the first six rows by searching for known Japanese column names. The provenance audit records all 20 workbooks, their filenames, byte sizes,
256-bit Secure Hash Algorithm (SHA-256) hashes, parsed sheet names, detected
header rows, and final field
mappings. The files total 15,158,836 bytes and have 20 distinct hashes. Seventeen
standardized fields are detected in the older workbooks; 19 are detected from
FY2018 onward. Sold-electricity and sales-revenue fields are not detected for
FY2005-FY2017, which is one reason the outcome is gross generation rather than
net export or revenue. Each workbook is identified by its filename, byte size, parsed sheet, detected header row, field mapping, and SHA-256 hash. The original download timestamps were not recorded, so the hashes identify the files used in this study but do not reconstruct the publisher's full file history.

# Appendix C. Closest studies

Table C.1 sets the closest studies beside this thesis (Section 2.5).

**Table C.1. Closest studies and how this thesis differs**

| Study | Unit and period | Main outcome | How facilities are followed | What this thesis does differently |
|:--|:--|:--|:--|:--|
| Cui et al. (2026) | 975 Chinese facilities and 2,151 incinerators; 2023 operations and scenarios to 2035 | Efficiency hierarchy and optimization | Facility and line database; facility histories are not the aim | Locates the hierarchy in Japan without an optimization model |
| Liu et al. (2025) | Chinese urban waste-energy-carbon systems | Effectiveness versus expansion | City systems, not linked facilities | Separates the spread of generators from the waste covered |
| Han et al. (2025) | Chinese incineration configurations and recovery outcomes | Pollutant control and resource recovery | Comparison of configurations | Keeps electricity results apart from pollutant and life-cycle outcomes, which are not observed |
| Sasao (2018) | Repeated observations of Japanese incinerators | Policy, technology, heat, and electricity | Repeated facilities; code breaks not addressed | Links lineages across the code breaks |
| Shino (2019) | 22 Tokyo incinerators, FY2012-FY2017 | Gross thermal efficiency and its factors; generation per waste input | Operating facilities followed by year | Decomposes gross MWh/t for the national fleet, where thermal data are incomplete |
| Chen et al. (2012); Yeh (2020) | Operating incineration facilities | Technical performance across activities; sources of revenue inefficiency | Persistent facility differences within performance samples | Uses observable components, because the inputs for benchmarking are unavailable |
