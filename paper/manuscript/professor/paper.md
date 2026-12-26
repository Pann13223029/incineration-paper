---
title: "What the Facility Count Hides"
subtitle: "Electricity Recovery at Japan's Municipal Incinerators, FY2005–FY2024"
author:
  - Pann Phetra
  - "Student ID: 13223029"
  - "Supervisor: Prof. Han Ji"
  - College of Sustainability and Tourism
  - Ritsumeikan Asia Pacific University
  - Graduation Thesis
date: "11 December 2026"
---

# Abstract

Japan publishes each year the share of incineration facilities that generate
electricity, but a count does not show how much waste they handle or how their
output differs. This thesis examines both for fiscal years (FY) 2005 to 2024,
using 23,593 annual records linked into 1,690 facility histories, here called
lineages. In FY2024, 41.1% of facility records reported a generator, yet
facilities that generated electricity handled 80.1% of recorded waste. The
count hides the volume of waste covered. The share of records with a generator
rose by 19.5 percentage points from FY2005, but by only 2.2 points among the
732 lineages observed in both years. In 56 places where a new facility of 100
tonnes per day or more followed a closed one, the number with a generator rose
from 17 to 56. Of 140 non-generating facilities of that size that kept running
from FY2005 to FY2024 without a rebuild, only 13 began to generate. Whether a
facility generates therefore appears to be settled mainly when it is built or
rebuilt. Among facilities that generate, those started before 1990 have 79.1%
less generating capacity than those started in 2010 or later, after adjusting
for facility size, technology, and year. How fully the generators are used
differs less. Gross electricity per tonne of all waste almost doubled. Wider
coverage and larger generators relative to facility size each account for about
two-fifths of the rise. The links are not independently validated, and no
result is causal.

**Keywords:** municipal solid waste, incineration, waste-to-energy, Japan,
generator sizing, capacity factor

# 1. Introduction

Japan's municipal waste system relies heavily on incineration, which reduces
the volume of waste, treats it hygienically, and releases heat that can
generate electricity. Recovering that electricity does not make incineration
preferable to prevention, reuse, or recycling. Its value depends on facility
design, the properties of the waste, how the energy is used, and the wider
waste and electricity systems (Astrup et al., 2009, 2015; Brunner & Rechberger,
2015; European Commission, 2017).

The first problem is what the published statistics leave out. The Ministry of
the Environment reports that 415 of 991 incineration facilities, or 41.9%, had
power-generation equipment in fiscal year (FY) 2024 (Ministry of the
Environment Japan, 2026b). The records used here give 41.1%, mainly because
they include facilities that closed during the year (Section 3.4). The Ministry
also reports gross electricity per tonne of all incinerated waste. Gross means
before the facilities' own use is subtracted. This figure rose from 0.178
megawatt-hours (MWh) in FY2005 to 0.340 MWh in FY2024 (Ministry of the
Environment Japan, 2009, 2026b). The count gives a small facility the same
weight as a large one, and the national electricity figure does not show why it
rose. Neither shows how much waste the generating facilities handle.

A second problem is following the same facility over time. The Ministry's
annual workbooks have no identifier that lasts the whole period, because the
facility codes break twice. They are missing for FY2010-FY2012, and every code
changes between FY2019 and FY2020. If the codes were used as they stand,
facilities that simply continued would look new, and any comparison of the same
facilities over time would be distorted.

A third problem is the usual performance measure for a single facility: gross
electricity generated per tonne of waste, in MWh per tonne (MWh/t). This ratio
mixes three things. The first is generator size: how large the generator is
relative to the facility's processing capacity. The second is capacity factor:
how fully the generator is used over the year. The third is utilization: how
fully the processing capacity is used. Utilization works in the opposite
direction: with the same electricity output, a facility that handles fewer
tonnes shows a higher ratio. Read as a single measure of how well a facility
operates, it can make a difference in design look like a difference in
operation.

This thesis has three objectives for FY2005 to FY2024. The first is to measure
coverage, meaning how far electricity recovery reaches, by facilities, by
tonnes of waste, and by processing capacity. The second is to link each
facility's annual records into one continuous history, here called a lineage,
to see where the rise in coverage came from. The third is to separate gross
MWh/t into generator size, capacity factor, and utilization. The aim is
descriptive.

## 1.1 Research questions and scope

The thesis asks two research questions (RQs). The two answers are then combined
to show what accounts for the rise in electricity per tonne of all waste
(Section 4.4).

> **RQ1: Coverage and fleet composition.** How did the share of facility
> records reporting a generator change from FY2005 to FY2024? How does that
> share compare with the share of waste handled by facilities that generate
> electricity, and with the share of processing capacity at facilities with a
> generator? How much of the change remains among lineages observed in both
> years?

> **RQ2: Installed design and annual use.** Among facility records with valid
> generation data, how do installed electrical capacity and annual capacity
> factor differ between start-year cohorts after adjusting for scale, technology,
> and year? Under the same adjustments, how much of each cohort's difference in
> gross MWh/t is accounted for by generator size, capacity factor, and
> utilization?

RQ2 applies only to facilities that process waste and generate electricity. A
start-year cohort is a group of facilities that began operating in the same
period: before 1990, the 1990s, the 2000s, or 2010 and later.

The thesis does not explain why some facilities add a generator. Over the 20
years only 55 lineages first observed without a generator later reported one,
and 20 of these were new facilities whose generator was recorded later
(Appendix B.3).

**What the thesis finds.** The count hides the volume of waste covered. In
FY2024 about four in ten facility records report a generator, but the
facilities that generate handle about eight in ten tonnes of waste (Figure 1).
The facility share rose mainly through new or rebuilt facilities with
generators and the departure of small ones without. Few facilities that kept
running added one, so whether a facility generates appears to be settled mainly
when it is built or rebuilt. Among facilities that generate, older ones produce
less electricity per tonne, and the main difference is a smaller generator for
the size of the facility. How fully the generators are used differs less.
Electricity per tonne of all waste almost doubled. Wider coverage and larger
generators for the size of the facility each account for about two-fifths of
the rise.

![Figure 1. Coverage of electricity recovery at Japanese municipal incinerators, FY2005-FY2024, measured three ways. "Facilities" is the share of records reporting installed electrical capacity. "Throughput" is the share of annual waste processed at records reporting electricity output. "Capacity" is the share of processing capacity at records reporting installed electrical capacity. The throughput line shows waste handled at generating facilities, not waste converted to electricity.](../../figures/figure1_two_part_framework.png)

## 1.2 Significance and structure of the thesis

For research, the thesis links facility records across coding breaks that would
otherwise look like closures, and it checks the result against the owners' own
reports of new and closed facilities. For practice, it shows what kinds of
facilities still process waste without generating electricity. For society, it
shows that electricity recovery can grow while waste falls.

Section 2 reviews earlier research, Section 3 describes the data and methods,
Section 4 reports the results, Section 5 discusses them, and Section 6
concludes. The appendices give the formulas and coefficients (A), further
checks (B), and the closest studies (C).

# 2. Literature Review

## 2.1 Waste-to-energy within the waste hierarchy

Electricity recovery is one function of waste incineration, not its purpose.
Waste-to-energy facilities dispose of waste, recover electricity or useful
heat, and produce emissions and residues at the same time. Reviews and system
studies therefore do not judge incineration by electricity output alone (Astrup
et al., 2009, 2015; Brunner & Rechberger, 2015; Lombardi et al., 2015; Münster
& Meibom, 2010).

Comparative policy research places prevention, reuse, and material recycling
ahead of disposal (Sakai et al., 2011). European Union policy treats energy
recovery as one possible function of residual-waste treatment (European
Commission, 2017). This thesis takes the Japanese incineration fleet as given
and asks how electricity recovery is distributed within it.

## 2.2 Japan's policy and operating context

Japanese policy shapes what the facility records can show in four ways. First,
local measures that the workbooks do not record, such as charging households
for each bag of waste, reduce the quantity that reaches an incinerator (Sakai
et al., 2008).

Second, energy policy changed after the Fukushima Daiichi accident in March
2011. The feed-in tariff (FIT) began in July 2012 (Agency for Natural Resources
and Energy, 2017). Under it, electric utilities buy renewable electricity at a
fixed price. This includes electricity from waste incineration (Sasao, 2018),
but only the share from biomass, such as paper and food waste (Japan
Environmental Sanitation Center, 2024). The workbooks do not record grant
support. They record FIT use only from FY2020, eight years after the FIT began,
so the thesis does not estimate a Fukushima or FIT effect.

Third, facility scale has been a policy target since 1997. That year the
Ministry of Health and Welfare asked every prefecture to group municipalities
into blocks able to run continuous incinerators. The target was 300 tonnes per
day (t/day) or more, with a minimum of 100 t/day, and the main aim was to cut
dioxin emissions (Ministry of Health and Welfare Japan, 1997). The Ministry of
the Environment renewed the policy in 2019 and kept the 100 t/day minimum. It
reported that incinerators fell from 1,769 in FY1998 to 1,120 in FY2016, while
average capacity rose from 109 to 161 t/day (Ministry of the Environment Japan,
2019). Consolidation is therefore a likely contributor to fleet turnover,
meaning facilities that enter and leave the records.

Fourth, national support has come with efficiency conditions, and these are
stricter for larger facilities. From FY2009 to FY2013, a grant of one-half of
the cost instead of one-third required a minimum power-generation efficiency.
This is the share of the energy in the waste, and in any added fuel, that
becomes electricity. The minimum ran from 12% at 100 t/day or less to 25% above
1,800 t/day (Ministry of the Environment Japan, 2018). The test uses the
generator's rated output and the energy in the waste burned at full processing
capacity. At the heating value (energy per kilogram of waste) assumed in the
Ministry's manual, 12% corresponds to a generator of about 12 kW per t/day of
processing capacity, and 25% to about 25 kW. The test was therefore close to a
minimum for the generator size measured in RQ2. From FY2014 it became a minimum
energy recovery rate of 15.5% to 26.5%, which counts useful heat as well as
electricity (Arai, 2015).

The Ministry's published average efficiency for generating facilities rose from
10.7% in FY2005 to 14.6% in FY2024 (Ministry of the Environment Japan, 2009,
2026b). The two years are only roughly comparable, because from FY2016 the
workbooks label these values as nominal. Facilities due for completion in
FY2013-FY2017 averaged more than 20% when weighted by capacity (Uno, 2015).
Even among facilities of 70-100 t/day, Arai (2015) lists eight with
efficiencies of 10-19%.

These sources lead to an expectation: newer facilities should have larger
generators relative to their processing capacity, because a higher efficiency
standard means more electricity to generate from each tonne. RQ2 examines
whether facilities of different ages differ in generator size or in how fully
the generators are used.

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

## 2.4 Infrastructure persistence and record linkage

Incinerators last for decades, so the fleet's generating capacity may change
mainly as facilities are replaced. Research on socio-technical systems (Geels,
2004) and on carbon lock-in (Seto et al., 2016; Unruh, 2000) explains why
long-lived infrastructure and the systems around it are slow to change.
Existing energy infrastructure also commits future carbon dioxide emissions
(Davis et al., 2010).

Research on industry dynamics offers a way to measure such change. It splits an
aggregate change into change within continuing units and the contributions of
entering and exiting units. In US manufacturing, entry and exit are a
significant source of aggregate productivity growth (Foster et al., 2001).

The Japanese fleet gives reason to expect a similar pattern. In FY2012 only
about one-third of facilities of 100-300 t/day generated electricity (134 of
393). Those under 100 t/day, about half of all incinerators, hardly generated
at all (13 of 604) (Japan Environmental Sanitation Center, 2014). Where
generation is concentrated in large facilities and consolidation removes small
ones, coverage can rise through turnover with little change inside existing
facilities.

Testing this requires following the same facilities across years, so the result
depends on how records are linked. Record-linkage research treats the risk of
wrong links formally. In the probabilistic framework of Fellegi and Sunter
(1969), each pair of records is classed as a link, a non-link, or a possible
link. Linkage errors can enter an analysis as missing data, measurement error,
or an unrepresentative sample, and so bias its results (Doidge & Harron, 2019;
Harron et al., 2020). No labeled training data exist for these workbooks, so
this thesis uses transparent deterministic rules and checks them with a second,
probabilistic linkage (Section 3.2).

## 2.5 Closest studies and how this thesis differs

Three recent studies of China raise related questions. Cui et al. (2026) show
that large incinerators recover energy more efficiently than small ones. Liu et
al. (2025) emphasize effectiveness over expansion, and Han et al. (2025) apply
life cycle assessment to the environmental and economic performance of Chinese
facilities. For Japan, this thesis looks first at whether facilities recover
electricity at all.

Two studies of Japan are closest. Sasao (2018) follows 635 incinerators that
recover heat or electricity over 2007-2015. Electricity output rises with
processing capacity and 24-hour operation, and it falls with operating years.
The estimate combines whether a facility generates with how much it generates,
and it does not separate generator size from capacity factor. This thesis makes
both separations.

Shino (2019) studies the incinerators of Tokyo's special wards over
FY2012-FY2017. Electricity per tonne rose by 10.5%, which the study divides
into a 6.9% rise in gross thermal efficiency and a 3.5% rise in the estimated
heating value of the waste. The efficiency gain came with three replacements,
and the 16 facilities that ran throughout changed little. This thesis asks a
similar question for the whole country. Thermal data are incomplete in the
national records, so it splits electricity per tonne by a formula (Section
3.5.1), as index decomposition does in energy analysis (Ang, 2004).

Benchmarking studies rank facilities against the best performers, for Taiwan
(Chen et al., 2012; Yeh, 2020) and for Japan (Sasao, 2017). This thesis instead
uses a separate regression for each component, which shows where a difference
lies. Appendix Table C.1 summarizes each study and what this thesis does
differently.

## 2.6 Research gap and contribution

Several things are already known. Generation is concentrated in large
facilities (Japan Environmental Sanitation Center, 2014). In 2009, facilities
of 100 t/day or less were 55% of incinerators but burned 14% of the waste (Le &
Matsui, 2018), and 63% of all waste was burned at generating facilities
(Furubayashi, 2011). Morioka et al. (2009) show, with data to FY2006, that
later facilities were planned with larger generators for their capacity, and
that national generating capacity grew while small facilities closed. Motobe
and Sano (2015) attribute the rise in generation to better efficiency but give
no measured split. A report for the Ministry judged that rebuilding facilities
that do not generate would raise generation the most (JFE Techno-Research,
2014).

What is missing is measurement. No study was found that shows how much of the
rise in coverage came through facilities that stayed, entered, or left. None
separates generator size from capacity factor for the national fleet after
adjusting for facility size, and no earlier split of the national
electricity-per-tonne figure was found. This was not a systematic review, and
the methods themselves are not new.

The contribution is three national measurements over 20 years. The first is how
much of the rise in coverage came from facilities entering and leaving the
records, which requires links across the coding breaks. The second is how far
the gaps in electricity per tonne between older and newer facilities reflect
generator size instead of use. The third is what made up the rise in the
national figure.

# 3. Methodology

Table 1 defines the terms used in the rest of the thesis. Sections 3.2 to 3.5
explain how each is measured.

**Table 1. Key terms**

| Term | Meaning |
|:--|:--|
| Record | One facility in one fiscal year, as reported in the Ministry workbooks. There are 23,593. |
| Lineage | The records judged to describe the same continuing facility across years. There are 1,690. A lineage is an administrative link, not a verified physical site. |
| Asset episode | A stretch of a lineage with no large change in its reported configuration. There are 1,767. |
| Installed electrical capacity | The most power a facility's generator is built to produce, in kilowatts (kW). |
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
the Environment Japan, 2026a). The workbooks are also distributed through
Japan's official statistics portal (e-Stat, n.d.). The study covers 20 fiscal
years (April to March), FY2005-FY2024. The fields used are facility and
municipality information, reported start year, processing capacity, annual
throughput, furnace and facility attributes, installed electrical capacity, and
gross electricity generated. The reported heating value, heat use, and the
facility-change field are used only for checks. In the last of these, owners
report new, suspended, closed, and transferred facilities.

Appendix B.4 describes how the workbooks are read and how each file is
identified. No consistent series of net export exists for the study period, so
the thesis analyzes gross generation.

Reading the workbooks gives 23,599 rows. Six rows exactly duplicate another row
and are removed before linking, which leaves 23,593 records. Facility age is
the fiscal year minus the reported start year. Where the reported start year is
later than the fiscal year (355 records), age is treated as missing.

## 3.2 Linking records into lineages

All 3,716 records in FY2010-FY2012 lack an official facility code. FY2019 and
FY2020 both have codes, but the two years have no code in common. The thesis
therefore links records into lineages (Table 1) with its own procedure. A
lineage can continue even if the facility's owner, buildings, or equipment
changed.

The procedure is deterministic. It standardizes names and identifiers and compares records only within the
same prefecture, using name, municipality, start year, capacity, furnace
count, facility type, and official code. It links adjacent years first and
short gaps second, and each record can be linked to only one record in another
year. When a lineage reports a large change in its configuration, the records
after the change are treated as a new asset episode.

The result is 1,690 lineages and 1,767 asset episodes. Across the FY2019-FY2020
recoding, the procedure links 1,064 pairs of adjacent-year records, equal to
97.3% of FY2019 records. Across the gap in codes, from FY2009 to FY2013,
official codes alone match 882 facilities, while the procedure links 1,135
lineages.

Sixteen links, in 14 lineages, had only a narrow lead over the next-best
candidate, and the RQ2 analysis is repeated without them. The records were also
linked a second time, with a probabilistic method based on Fellegi and Sunter
(1969), and the RQ1 decomposition (Section 3.4) is repeated on them (Appendix
B.3). Appendix B.1 gives the full algorithm and its tests. The linkage has not
yet been validated independently (Section 5.4).

## 3.3 Samples for each research question

The two RQs use different samples, listed in Table 2. RQ1 uses every record.
RQ2 uses only records with a generator, waste throughput, and electricity
output that pass the engineering checks in Section 3.5.1. All results are
descriptive associations in administrative data, not causal effects.

**Table 2. Samples used in the analysis**

| Sample | Records | Lineages | Used for |
|:--|--:|--:|:--|
| All records | 23,593 | 1,690 | Annual coverage by facilities, throughput, and processing capacity (RQ1) |
| Records with a generator, throughput, and electricity output | 6,660 | 504 | Starting point for the engineering checks |
| Records that pass the engineering checks | 6,511 | 493 | Models of generator size and capacity factor (RQ2) |
| Generating records within the gross MWh/t and capacity-factor bounds, FY2005 and FY2024 | 671 (267 and 404) | 482 | Split of electricity per tonne of all waste (Table 9) |

## 3.4 RQ1: coverage measures and fleet composition

RQ1 uses three coverage measures. *Facility coverage* is the share of all
records that report installed electrical capacity. *Throughput coverage* is the
share of recorded waste processed at facilities that report electricity output.
*Capacity coverage* is the share of national processing capacity at facilities
that report installed electrical capacity. As a check, facility coverage is
also calculated only among records with waste throughput. Throughput coverage
uses electricity output because a facility with a generator does not
necessarily generate in every year.

In the FY2024 records, 417 of 1,014 report installed electrical capacity, or
41.1%. The Ministry's published share is 41.9%, or 415 of 991, mainly because
it leaves out facilities that closed during the year and one set up by a
prefecture (Ministry of the Environment Japan, 2026b, 2026c). The same rule
applied here gives the same 991 facilities (Appendix B.3). This thesis keeps
all 1,014 records, because 11 of the 22 reported as closed still handled waste
in FY2024. Leaving out the 22 does not change the finding (Appendix B.3).

The annual percentages describe a different set of facilities each year, so a
rise does not show that existing facilities added generators. The comparison is
therefore repeated for lineages observed in both years, and for two stricter
groups: lineages that stay in the same asset episode, and lineages observed in
all 20 fiscal years. An exact decomposition (Melitz & Polanec, 2015) splits the
national change into three parts. One is the change within lineages observed in
both years. The others come from *appearing* lineages, observed in FY2024 but
not FY2005, and *disappearing* lineages, observed in FY2005 but not FY2024. A
lineage can appear or disappear because of reporting or linking as well as
construction or closure, so these groups are not verified openings or closures.
Appendix A gives the formulas.

Three further checks help to interpret the turnover. The first uses reported
start years and last throughput, and the second the facility-change field. The
third compares the share of facilities that generate by start year, above and
below 100 t/day, the minimum scale in the 1997 policy (Section 2.2). All three
rest on what the same owners report, so they can support a reading but cannot
verify it.

## 3.5 RQ2: generator size, capacity factor, and utilization

### 3.5.1 Definitions and sample

RQ2 separates what is installed from how much it is used. For facility $i$ in
year $t$, $G_{it}$ is annual gross generation in MWh and $W_{it}$ is annual
throughput in tonnes. $K_{it}$ is installed electrical capacity in kW, and
$C_{it}$ is processing capacity in t/day. Four ratios are defined:

\[
Y_{it}=\frac{G_{it}}{W_{it}}
\quad\text{(gross MWh/t: electricity generated per tonne)},
\]

\[
D_{it}=\frac{K_{it}}{C_{it}}
\quad\text{(generator size, kW per t/day)},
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

The factor 8.76 converts one kW running for all 8,760 hours of a year into MWh.
The capacity factor $F$ is calculated from annual reports instead of meter
readings, so it is an approximate measure of how fully the generator was used.
The four ratios are linked by an exact identity:

\[
Y_{it}=\frac{8.76}{365}\frac{D_{it}F_{it}}{U_{it}}
=0.024\frac{D_{it}F_{it}}{U_{it}}.
\]

Gross MWh/t therefore rises with generator size and capacity factor and falls
with utilization. For example, a facility with a generator size of 14 kW per
t/day, a capacity factor of 0.6, and utilization of 0.5 generates $0.024 \times
14 \times 0.6 / 0.5 = 0.403$ MWh/t. Halving the generator size halves that
figure. If utilization halves while the capacity factor stays the same, the
figure doubles. This is arithmetic: the same electricity is divided by half the
tonnes. Utilization is not expected to reach 1. Japanese incinerators have
commonly been sized for 280 operating days a year with a 4% allowance for
stoppages (Doami et al., 2019), or a utilization of about 0.74.

The sample for RQ2 requires installed capacity, throughput, and gross output
all above zero. A record is excluded if gross MWh/t is outside 0.01-0.80,
capacity factor outside 0.02-1.20, utilization outside 0.02-1.20, or generator
size outside 0.1-100 kW per t/day. Records with a missing or negative age, or
with any model variable missing, are also excluded. Of the 6,660 records with a
generator, throughput, and output, 149 fail at least one check, which leaves
6,511 records in 493 lineages. Appendix B.2 explains why the bounds are needed.

### 3.5.2 Models of generator size and capacity factor

Two regression models compare start-year cohorts. The first explains installed
electrical capacity by processing capacity, start-year cohort, furnace count,
technology group (the type of furnace and the type of facility), and fiscal
year. Because processing capacity is held fixed, its cohort differences are
differences in generator size. The second explains capacity factor by the same
variables. It is estimated twice: on all 6,511 records, and without the 181
records from a facility's own start year. Operating mode is left out, because
6,500 of the 6,511 records report full continuous operation.

Both models are linear regressions (ordinary least squares). They compare
cohorts as if the facilities had the same size, technology, and year. The
outcome is in logarithms, so each cohort difference can be converted to a
percentage. The standard errors are clustered by lineage, which allows for
repeated records from the same facility (Wooldridge, 2010). Facilities started
in 2010 or later are the reference cohort, with which every other cohort is
compared. Appendix A gives the full specifications.

The reported start year is not a verified date of generator installation.
Within any fiscal year, start-year cohort and facility age carry the same
information, so differences between cohorts combine the design standards of the
time, aging, and survival. Survival means that older facilities still in the
records may differ from those already closed.

### 3.5.3 Decomposition of cohort differences

The decomposition shows how much of each cohort's difference in gross MWh/t
corresponds to each part of the identity. Four regressions use exactly the same
records and variables, with the logarithms of generator size, capacity factor,
utilization, and gross MWh/t as outcomes. Because the identity links the four
outcomes, each cohort's difference in gross MWh/t equals its generator-size
difference plus its capacity-factor difference minus its utilization
difference.

Ten robustness checks repeat the decomposition with alternative samples,
bounds, and time periods (Appendix Table A.2). A further check uses the
reported heating value to split each cohort gap into the energy content of the
waste and its conversion to gross electricity.

## 3.6 Linking the two questions

Gross electricity per tonne of *all* recorded waste, including the waste at
facilities that do not generate, joins the two questions. It equals throughput
coverage (RQ1) multiplied by gross MWh/t at the generating facilities (RQ2),
which splits further by the identity in Section 3.5.1. The change between
FY2005 and FY2024 therefore divides exactly into four factors (Appendix A.1).

# 4. Results

## 4.1 RQ1: facility counts understate the share of waste covered

Facility coverage rises from 21.6% of records in FY2005 to 41.1% in FY2024.
Facilities that generate electricity handle a much larger share of the waste:
throughput coverage rises from 60.5% to 80.1% over the same period. The reason
is size. In FY2024 a facility that generated electricity handled about 60,000
tonnes on average, against about 13,000 tonnes at a facility that processed
waste without generating. Capacity coverage rises from 56.0% to 70.5%. Figure 1
shows that the gap between the facility count and the share of waste persists
throughout.

Table 3 shows FY2024 in detail by dividing the 1,014 records into four groups
that do not overlap. The 410 records with both throughput and electricity
output handle 80.1% of the waste, and the 469 that process waste without
generating handle the other 19.9%. Another 135 records report no throughput in
FY2024. Of these, 106 were suspended, 13 were under construction, 11 were
reported as closed, and five give no reason.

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
of them report no throughput or output. Two records report output without a
generator, because they share the generator of another line at the same site.

Counting only the 879 records with waste throughput narrows the gap between the
facility count and the share of waste but does not remove it. Among them, 408
report a generator, or 46.4%, and 410 report electricity output, or 46.6%.
Capacity coverage among the same records is 75.4%.

## 4.2 RQ1: the rise came from change in the recorded fleet

Little of the 19.5-point rise in facility coverage is found among lineages
observed in both years (Table 4). Among these 732 lineages, coverage rises from
29.9% to 32.1%, or 2.2 points: 29 gained a generator and 13 no longer report
one. Eleven of the 13 processed no waste in FY2024. Two stricter groups also
show only a small change. Coverage rises by 0.9 points among lineages in the
same asset episode and by 2.5 points among those observed in all 20 fiscal
years.

Most of the 29 gains came from rebuilding or very small generators. By their
reported start years, 11 of the 29 were rebuilt, and 14 others added a
generator of 350 kW or less, small for their processing capacity. If generators
of that size are not counted, coverage rises by 17.7 points in all records but
by only 0.4 points among lineages observed in both years.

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
capacity: all 1,318 in FY2005 and 1,009 of 1,014 in FY2024. Twenty-one of the
732 lineages were reported as closed in FY2024. Changes are calculated before
rounding.

Appearing and disappearing lineages differ sharply. Only 11.3% of the 586
disappearing lineages report a generator, against 64.5% of the 282 appearing
ones. The appearing ones are also larger, with a median processing capacity of
128 t/day against 50.5 t/day.

In the exact decomposition (Section 3.4), lineages observed in both years
contribute 2.19 of the 19.50 points, appearing lineages 9.02, and disappearing
lineages 8.29. Disappearing lineages raise national coverage because few of
them had a generator, so the share among those that remain is higher. Among
records that processed waste, the rise is 23.4 points, and lineages that
processed waste in both years supply 4.3 of them. The fleet also moved toward
larger facilities: the share of records at 100 t/day or more rose from 44.5% to
56.9%, and at 300 t/day or more from 15.3% to 18.3%.

Two sources suggest that most of this turnover is real construction,
rebuilding, and closure. The first is the reported start year, although the
linking also uses it. Of the 282 appearing lineages, 234 (83.0%) report a start
year of 2005 or later, including 167 of the 182 with a generator. Old
facilities wrongly split in two would mostly report an earlier year, as the 732
lineages observed in both years do. Only 66 of those (9.0%) report 2005 or
later. Most disappearing lineages had also stopped processing waste: 359 of the
586 (61.3%) report no throughput in their last record.

The second is the facility-change field, which the linking does not use. Owners
reported 220 of the 282 appearing lineages (78.0%) as new after FY2005 and 432
of the 586 disappearing ones (73.7%) as closed. Among those last seen since
FY2007, when the field first marks closures, the share is 81.2%. Broken links
would rarely look like this. To imitate them, the histories of lineages
observed in both years were cut at a random year, and only about 3% of the
later parts report a new facility. Lineages reported as new or closed supply
14.7 of the 17.3 points that come from appearing and disappearing lineages.

Some links do appear to be missing. Of the 282 appearing lineages, 48 report a
start year before 2005, and 40 of these closely match a disappearing lineage
(Appendix B.3). With all such pairs joined, lineages observed in both years
would supply 2.20 points instead of 2.19. The probabilistic linkage gives 0.8
points, mainly because it counts rebuilt facilities as new.

Both checks mostly miss a site rebuilt under a new start year. Of the 182
appearing lineages with a generator, 98 share a municipality code with a
disappearing lineage, so many may be rebuilt sites. If lineages were paired by
municipality and every pair were one rebuilt site, those observed in both years
would supply 9.9 of the 19.5 points. The evidence therefore supports real
openings and closures for most of these lineages, but it cannot separate new
sites from rebuilt ones. In either case the generator arrives with
construction.

Whether a facility generates also differs strongly by start year (Table 5).
Among facilities of 100 t/day or more that processed waste in FY2024, 26.8% of
those started before 1990 generate, against 99.3%, or 134 of 135, of those
started in 2010 or later. The older groups looked much the same in FY2005, when
29.2% of the pre-1990 group, 47.5% of the 1990s group, and 83.3% of the 2000s
group generated. The difference by start year is found mainly below 300 t/day:
every facility of 300 t/day or more started since 1990 generates.

Few facilities that kept running began to generate. In FY2005, 298 lineages of
100 t/day or more processed waste without generating. By FY2024, 129 of them
had left the records without ever reporting a generator, 17 processed no waste,
and 152 were still running. Of the 152, 12 report a start year at least five
years later than before, which suggests rebuilding, and nine of these generate.
Of the other 140, only 13 generate, ten of them with a generator of 350 kW or
less.

Replacement looks different. In 56 places (municipality codes), a facility
reported as closed was followed within a few years by one of 100 t/day or more
reported as new (Appendix B.3). A closed facility had a generator in 17 of the
56 places, and a new one had a generator in all 56. All 39 places without a
generator therefore gained one, against 13 of the 140 facilities that kept
running. A shared code does not prove that one facility replaced the other. Of
175 facilities of this size that started since 2005 and whose first operating
year is in the records, 171 reported a generator in that year.

Below 100 t/day the average for new facilities hides a split. Among those
started in 2010 or later, 24 of 27 at 70-99 t/day generate, against 2 of 64
below 70 t/day. This matches the Ministry's manual, which says that generating
equipment is often difficult to install below that size (Ministry of the
Environment Japan, 2018).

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
facilities of 100 t/day or more. The 145 facilities of this size that started
before 2000 and do not generate (60 from before 1990 and 85 from the 1990s)
processed 3.53 million tonnes. That is 57.5% of the waste without generation
and 11.4% of all waste. Most are not large: 111 are below 200 t/day. Four were
reported as closed in FY2024.

## 4.3 RQ2: cohorts differ mainly in generator size

In the RQ2 sample, the pre-1990 cohort falls from 66 records in FY2005 to 22 in
FY2024, and the 2010-or-later cohort grows from 7 records in FY2010 to 156 in
FY2024 (Appendix Table A.4).

Start-year cohorts differ much more in generator size than in capacity factor
(Table 6). Median generator size rises from 5.33 kW per t/day for facilities
started before 1990 to 20.59 for those started in 2010 or later. Median gross
MWh/t rises in parallel, from 0.145 to 0.475. Median capacity factor varies
much less and shows no steady trend: it is lowest in the 2000s cohort (0.561)
and highest in the newest (0.664). The older the cohort, the lower its median
utilization.

**Table 6. Medians in the RQ2 sample by start-year cohort**

| Cohort | Records | Generator size (kW per t/day) | Capacity factor | Utilization | Gross MWh/t |
|:--|--:|--:|--:|--:|--:|
| Before 1990 | 869 | 5.33 | 0.619 | 0.536 | 0.145 |
| 1990-1999 | 2,051 | 10.83 | 0.625 | 0.576 | 0.283 |
| 2000-2009 | 2,443 | 15.83 | 0.561 | 0.619 | 0.348 |
| 2010 or later | 1,148 | 20.59 | 0.664 | 0.684 | 0.475 |
| All cohorts | 6,511 | 14.00 | 0.607 | 0.609 | 0.327 |

The regression models (Section 3.5.2) confirm the pattern. Compared with the
2010-or-later cohort, generator size is 79.1% lower for facilities started
before 1990 (95% confidence interval [CI] 75.3%-82.3% lower), 58.6% lower for
1990-1999 (53.2%-63.5%), and 23.5% lower for 2000-2009 (16.7%-29.6%). Leaving
out the 173 records with a generator of 500 kW or less makes the gaps smaller,
at 76%, 53%, and 19%, but keeps their order. Installed electrical capacity also
rises more than in proportion to processing capacity. With everything else in
the model equal, a facility with 1% more processing capacity has about 1.5%
more installed electrical capacity (elasticity 1.532, 95% CI 1.447-1.617).

Table 7 compares capacity factor twice, because a facility's first year is
often only part of a year, which lowers its capacity factor. Of the 181 records
from a facility's own start year, 148 are in the newest cohort. Counting them
pulls that cohort down, so the older cohorts look closer to it than they are.

**Table 7. Capacity factor compared with the 2010-or-later cohort, on all records and without start-year records**

| Cohort | All records | Without start-year records |
|:--|--:|--:|
| Before 1990 | +1.6% (-6.9% to +10.8%) | -7.8% (-15.5% to +0.5%) |
| 1990-1999 | +2.1% (-5.0% to +9.6%) | -7.0% (-13.3% to -0.2%) |
| 2000-2009 | -9.0% (-14.3% to -3.3%) | -16.1% (-20.9% to -11.0%) |
| 2010 or later | reference | reference |

*Note.* Each value is a percentage difference in capacity factor, with its 95%
CI in parentheses, calculated from unrounded estimates. Both columns adjust for
processing capacity, technology, furnace count, and fiscal year
(Section 3.5.2). The second column uses 6,330 records.

The 2000s cohort uses its generators less fully than the newest, by 9% to 16%.
For the two oldest cohorts the difference is small. On all records they are
about 2% higher, and both CIs include zero, which means no clear difference.
Without start-year records they are 7% to 8% lower, although the CI for the
pre-1990 cohort just includes zero. In every older cohort, this difference is
smaller than the difference in generator size.

Table 8 puts the three parts together. Percentage gaps do not add up, so each
part is a difference in logarithms from the 2010-or-later cohort, after the
same adjustments. Utilization is shown with its sign reversed, because higher
utilization lowers gross MWh/t, so the three columns sum to the total gap
before rounding. For example, a generator-size difference of -1.565 equals the
79.1% gap above.

**Table 8. Decomposition of cohort differences in log gross MWh/t**

| Cohort | Generator size | Capacity factor | Utilization (sign reversed) | Total gap | Total gap in percent |
|:--|--:|--:|--:|--:|--:|
| Before 1990 | -1.565 | +0.016 | +0.299 | -1.250 | 71.3% lower |
| 1990-1999 | -0.883 | +0.020 | +0.172 | -0.690 | 49.8% lower |
| 2000-2009 | -0.267 | -0.094 | +0.089 | -0.272 | 23.8% lower |

Generator size is the largest part of the gap for every older cohort. For the
pre-1990 and 1990s cohorts it alone would make a larger gap than the one
observed (125% and 128% in logarithms), and the capacity-factor part is near
zero. Their lower utilization enters the identity with the opposite sign and
offsets part of the difference. This is arithmetic, not a gain from burning
less. When a facility handles less waste than the year before, its capacity
factor falls about in proportion, and its gross MWh/t does not rise on average
(Appendix B.3).

For the 2000s cohort, generator size is 98% of the gap, and its lower capacity
factor (-0.094) and lower utilization (shown as +0.089) nearly cancel. Without
start-year records, however, generator size (-0.265) and capacity factor
(-0.175) are close, and the lead of generator size is not statistically clear
(difference -0.09, 95% CI -0.21 to +0.03). Figure 2 shows the model results and
the decomposition together.

![Figure 2. Differences between start-year cohorts in the 6,511 records from 493 lineages that pass the engineering checks. Older cohorts have smaller generators, by 23.5% to 79.1% (Panel A), and generator size is the largest part of each gap in gross MWh/t (Panel C). Panels A and B show percentage differences from the 2010-or-later cohort in generator size and capacity factor, at the same processing capacity, technology, and year. In Panel B, open markers use all records and filled markers leave out records from a facility's own start year (Table 7). Panel C splits each cohort's difference in log gross MWh/t into its three parts, and the short vertical mark is the total gap. Utilization is shown with its sign reversed, as in Table 8, and a log difference of -0.69 is a halving. Bars are 95% confidence intervals clustered by lineage.](../../figures/thesis_cohort_components.png)

The ordering holds in all ten robustness checks: generator size is the largest
part of every gap (Appendix Table A.2). The gaps are also not explained by the
energy content of the waste. On the 5,806 records with a plausible reported
heating value, the part of each gap that comes from it is at most 0.05 in
logarithms (Appendix Table A.3). Off-site heat supply explains part of them at
most. About two-thirds of the records in the two oldest cohorts report it,
against 31% in the newest. Among records without it, the gaps are smaller, at
-1.17, -0.52, and -0.24 (Appendix A.3).

Two further checks bear on what the cohort gaps mean. First, generator size
does not fall with age within a lineage. Among 173 lineages in the sample in
both FY2005 and FY2024 whose reported start year moved by less than five years,
the median change is zero (Appendix B.3). Installed capacity is also a rated
figure, which does not fall as equipment wears. Aging is therefore an unlikely
reason for the generator-size gap, although it remains possible for capacity
factor and utilization. Second, the pre-1990 cohort shrinks over the period, so
survival could matter. Keeping only the 401 lineages still in the sample in
FY2024 leaves the gaps almost unchanged (Appendix Table A.2).

## 4.4 Both questions: electricity per tonne of all waste almost doubled

The two answers meet in one national figure: gross electricity per tonne of all
waste. It equals throughput coverage (RQ1) multiplied by gross MWh/t at the
generating facilities (RQ2). The Ministry gives 0.178 MWh for FY2005 and 0.340
MWh for FY2024 (Ministry of the Environment Japan, 2009, 2026b), and the
records used here give 0.178 and 0.339. Table 9 leaves out records whose gross
MWh/t or capacity factor is implausible (Section 3.5.1), which gives 0.171 and
0.338. In every version the figure almost doubled.

After these exclusions, 59.4% of the waste went to facilities generating 0.288
MWh/t in FY2005, and 79.7% to facilities generating 0.425 MWh/t in FY2024.
Generation rose by about half, while recorded waste fell by 22%, from 39.79 to
30.84 million tonnes. Table 9 splits the rise into four factors.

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
The utilization ratio is inverted because utilization is a divisor in the
identity. The share of the rise is each factor's part of the change in logarithms.

Wider coverage supplies 43% of the rise and larger generators for the size of
the facility 41%, or 84% together. Generator size here is relative: the average
generator grew by only 6% in kilowatts, while the average generating facility
became a fifth smaller. Lower utilization adds 22%. The capacity factor is
slightly lower in FY2024 and offsets 6%, so fuller use of the generators did
not add to the rise.

Coverage widened mainly because waste at facilities without generation fell by
61%, from 15.7 to 6.1 million tonnes. On all records, generating facilities
handled only 3% more waste than in FY2005. These totals do not show where the
waste went, because the facilities in each group changed. The energy content of
the waste explains little of the rise: where a plausible value is reported it
rose by about 3%, which would account for about 4% of the change in logarithms.

On all records the ratio is 1.90 and each share moves by less than two points.
The two main shares are also similar when the comparison starts in any year
from FY2006 to FY2010. The other two are not: capacity factor then supplies
-3.8% to 16.4% and utilization 4.4% to 22.1% (Appendix B.3). Whether fuller use
of the generators added to the rise therefore depends on the starting year.
Together the two supply a steadier 16% to 22%.

The same rise can also be divided by which facilities changed. These shares
cannot be added to those in Table 9. Appearing and disappearing lineages
account for more than half of the rise in the national figure: 55% by the
method of Section 4.2 and 70% by two other common methods (Appendix B.3). The
rest comes from lineages observed in both years, mainly because all their
waste, burned with or without generation, fell by 24% while their generation
rose by only 5%. Generation rose only in the 54 lineages whose reported
configuration changed. In the 678 that stayed in the same asset episode, it
fell by 6%.

# 5. Discussion

## 5.1 Answers to the research questions

**RQ1: coverage depends on what is counted, and it rose with a changing
fleet.** About four in ten facility records report a generator, but those
facilities hold 70.5% of processing capacity. The facilities that generate
handle about eight in ten tonnes. The 19.5-point rise since FY2005 does not
mean that many existing facilities added generators. Appearing and disappearing
lineages supply 17.3 of the 19.5 points. Of the 182 appearing lineages with a
generator, 159 were reported by their owners as new, which is consistent with
generators arriving with new or rebuilt facilities.

**RQ2: cohorts differ in what is installed more than in how it is used.** Older
cohorts have generators that are 23.5% to 79.1% smaller after adjustment, and
this is the largest part of their gap in electricity per tonne. For the 2000s
cohort its lead is not statistically clear once start-year records are left
out. Older cohorts use their generators about as fully as the newest or
somewhat less. They also process less waste for their capacity, which offsets
part of the gap in the identity. Gross MWh/t should therefore not be read as a
single score of operating efficiency.

**Both questions: wider coverage and larger generators for the size of the
facility make up most of the rise in electricity per tonne of all waste.** The
two changes contributed about equally (Table 9). Utilization and capacity
factor together supply the other 16% to 22%, depending on the starting year.
Counted from FY2005, all of this comes from lower utilization. Both main
factors rose mostly through turnover (Appendix B.3), which points to what is
built more than to how it is run.

## 5.2 Relation to prior research

Energy recovery differs by size elsewhere too. In China, incinerators above 750
t/day recover energy about 36% more efficiently than those below 300 t/day (Cui
et al., 2026). In Japan the size difference shows first in coverage: most small
facilities do not generate electricity at all.

The generator-size result confirms and extends an earlier one. Morioka et al.
(2009) found that planned generator output relative to capacity rose with start
period, for facilities started by 2007. This thesis adds the size of the gap
after adjustment, the facilities started since 2010, and the finding that
capacity factor differs much less. The Tokyo evidence agrees, since electricity
per tonne rose there with three replacements (Shino, 2019). Sasao (2018) finds
that electricity output falls with operating years while heat output rises, and
suggests that older facilities gave priority to heat. Off-site heat supply is
indeed more common in the older cohorts here, but it explains at most part of
the gaps (Section 4.3).

Grant conditions (Section 2.2) are consistent with the pattern for recent
facilities. The FY2009-FY2013 test implies a generator size for each facility
size, at the manual's assumed heating value. In FY2024, 85% of the generating
facilities started since 2010 reach that size, against 49% of those from the
2000s and 14% of those from the 1990s. This is a comparison, not evidence that
the grant caused the change.

Japanese consolidation policy (Section 2.2) is a plausible explanation for the
turnover in the records. A 2024 notice shows that incinerators of 100 t/day or
more hardly changed in number, from 550 in FY1998 to 569 in FY2022. Smaller
ones fell from 1,219 to 447 (Ministry of the Environment Japan, 2024). The
groups in Table 4 show the same shift away from facilities below 100 t/day, the
minimum in the 1997 and 2019 policies. Not all renewal is merger, however. Of
222 incinerators due for renewal by 2020, 43 were moving to joint treatment.
Another 75 were rebuilt, or planned to be, by their own authority, and 75 kept
running after repair (Kusube & Kawai, 2021). The records used here do not show
which facilities were merged or replaced, so this explanation is not tested.

The stability of generator size connects these findings to the lock-in
literature (Seto et al., 2016; Unruh, 2000). Generator size usually stays the
same while a facility runs (Section 4.3), so a choice made at construction
tends to last. The 2024 notice makes the same point: facilities built now may
operate until about 2050 (Ministry of the Environment Japan, 2024).

## 5.3 Implications for research, practice, and society

The main implication concerns timing. Few facilities that kept running added a
generator, while nearly every new one of 100 t/day or more has one (Section
4.2). Generator size also usually stays the same (Section 4.3). In Japan,
whether a facility generates, and with how large a generator, therefore appears
to be settled mainly when it is built or rebuilt. This reading rests on
descriptive evidence and is not a tested effect.

Size sets a limit. New facilities below about 70 t/day rarely generate, while
most of those from 70 t/day upward do, which fits the Ministry's guidance
(Section 4.2). This line is below the 100 t/day minimum of the 1997 and 2019
policies and far below the 300 t/day that the 2024 notice treats as desirable.

**For research.** Studies that use the Ministry's facility codes should not
treat the FY2020 recoding as replacement, because the procedure used here links
97.3% of FY2019 records across it. Studies of electricity output should
separate generator size from capacity factor before drawing conclusions about
operation.

**For practice.** The Ministry's headline count, 41.9% of incinerators with
power-generation equipment, could be published together with throughput and
capacity coverage. In FY2024 the 469 facilities that processed waste without
generating handled 6.14 million tonnes, or 19.9% of recorded waste. This is all
the waste that wider coverage could still add, not an estimate of what is
feasible. Many of these facilities still use heat: 293 of the 469 report some
use, mostly hot water on site, and they handle 15.2% of all waste. The other
176 report none and handle 4.7%.

More than half of the waste processed without generating electricity goes
through the 145 non-generating facilities of 100 t/day or more that started
before 2000 (Table 5). They are at least 25 years old, so generation could be
considered when their renewal or merger is planned. The records do not show
which of them will be rebuilt, merged, or closed. The 2024 notice asks
prefectures for new consolidation plans (Ministry of the Environment Japan,
2024), which could be monitored with the same three measures.

Replacement is not the only route: national grants also support improvement of
equipment at existing facilities (Ministry of the Environment Japan, n.d.).
Facilities that keep running have seldom started to generate, however (Section
4.2), so extending the life of one without a generator may postpone electricity
recovery.

The total processing capacity of generating facilities grew by 19% between
FY2005 and FY2024, but the waste they handled grew by only 3%. MWh per tonne
should therefore be read together with utilization, because the same output
divided by fewer tonnes gives a higher figure. This matters in practice,
because the Ministry gives electricity generated per tonne of waste as an
example energy target for municipal plans under the national grants (Ministry
of the Environment Japan, n.d.). Generating facilities should be compared at
the same generator size, utilization, and start-year cohort. Even then, a
remaining difference in gross MWh/t may come from the energy in the waste, heat
supplied off site, or planned outages.

These implications do not rank projects, which also depend on capital costs,
waste-supply agreements, grid and heat demand, and emissions controls.

**For society.** Electricity recovery grew while waste fell. Recovering
electricity can reduce wasted combustion heat, but it does not make waste
prevention, reuse, and recycling unnecessary.

## 5.4 Limitations and future research

The limitations are given in order of their importance for the findings.

**The lineages are inferred.** No separate registry of physical sites was used
to check ownership, construction, or closure. A facility rebuilt under a new
name or start year may be linked as a new lineage, so some of the turnover may
be rebuilding on an existing site. Nationwide municipal mergers in the early
years also changed municipality codes and names, so some links in merged areas
may be missed or wrong. The linkage has not been validated independently
(Appendix B.1). The reported start years and the owners' reports of new and
closed facilities support the reading of the turnover (Section 4.2). Both come
from the same survey, and neither separates new sites from rebuilt ones. This
affects every split by group of lineages (Sections 4.2 and 4.4). Generators
mostly arrive with construction whether the site is new or rebuilt, but wrong
links could weaken that reading. The annual coverage figures and Table 9 use no
linking.

**Start-year cohorts cannot fully separate design from aging and survival.**
Aging is an unlikely explanation for generator size but a possible one for
capacity factor and utilization (Section 4.3). Closures before FY2005 cannot be
checked. The reported start year is also not an equipment date, so a cohort can
mix original design with later equipment. The models cannot correct for which
old facilities survived (this also affects Table 5), for replacements that were
not recorded, or for cohorts that report differently. RQ2 also covers only
facilities that generate, which are a minority of the oldest cohort, so its
gaps do not describe older facilities as a whole.

**Reported ratings and first years affect the ratios.** Annual ratios assume a
full year of operation, so a facility's first or last year understates its
capacity factor and utilization. Connection rules may also shape generator
size, as Morioka et al. (2009) noted. Equipment below 2,000 kW can in principle
connect to a high-voltage distribution line if it meets technical requirements
(Ministry of the Environment Japan, 2026b). In FY2024, 28 of the 417 facilities
with a generator report a rating just below this limit, between 1,950 and 1,999
kW.

**The results are descriptive.** Within a year, the waste handled, maintenance,
generator use, and output all affect one another, so the models cannot show
which one causes the others. No causal effect is estimated.

**The generation data are gross.** Gross generation is not net export, and
on-site use and useful heat are incompletely reported. Gross MWh/t is not the
European Union R1 energy-efficiency indicator (Grosso et al., 2010). It is also
not a life-cycle or economic measure. Heating values are self-reported on an
undocumented basis, so they are used only for the checks in Sections 4.3 and
4.4.

Future research has three priorities. First, commissioning, procurement, or
equipment records should be used to verify the lineages and the owners'
reports, and to separate new sites from rebuilt ones. Second, records of net
export, on-site use, useful heat, outages, costs, and waste composition are
needed to describe project and operating performance. Third, causal evaluation
of the FIT, subsidies, retrofits, or replacement should wait until records show
which facilities each policy reached from its start and allow credible
comparison groups.

# 6. Conclusion

Japan's municipal incineration fleet looks different depending on what is
measured. The facility count hides the volume of waste covered. In FY2024,
41.1% of records report a generator, yet facilities that generate electricity
handle 80.1% of throughput, and facilities with a generator hold 70.5% of
processing capacity. The other 19.9% of waste is processed without generating
electricity, and more than half of it goes through facilities of 100 t/day or
more that started before 2000.

Three findings describe how the fleet reached this point. First, facility
coverage rose by 19.5 points from FY2005, but by only 2.2 points among lineages
observed in both years. The rise came mainly from small facilities without
generators leaving the records and larger ones with generators entering them.
Their owners reported most of them as closed or new. Second, among the
facilities that generate, older start-year cohorts have generators 23.5% to
79.1% smaller after adjustment. Generator size is the largest part of every
older cohort's gap in gross MWh/t, clearly so for facilities started before
2000. How fully the generators are used differs less. Third, electricity per
tonne of all waste almost doubled while waste fell by 22%. Wider coverage and
larger generators for the size of the facility each account for about
two-fifths of the rise. The rest comes from lower utilization, not from fuller
use of the generators.

Together the findings suggest that whether a facility generates, and with how
large a generator, is settled mainly when it is built or rebuilt. In 56 places
where a new facility of 100 t/day or more followed a closed one, the number
with a generator rose from 17 to 56. Of 140 non-generating facilities of that
size that kept running from FY2005 to FY2024 without a rebuild, only 13 began
to generate, mostly with very small generators. If this pattern continues,
electricity recovery is most likely to change through decisions on replacement,
consolidation, and life extension. Monitoring should report coverage by
facilities, by throughput, and by processing capacity together. None of these
associations is causal.

The links between records are not independently validated. The next steps are
to check the links and the owners' reports against site records, and to add
data on net export, useful heat, and cost.

# Acknowledgments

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

Brunner, P. H., & Rechberger, H. (2015). Waste to energy – key element for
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

Doami, R., Yamada, T., Nakao, A., Yamamoto, S., Yamamoto, Y., & Yoshida, N.
(2019).
Feasibility study on renewal of aging waste incineration plants under declining
population [in Japanese]. *Journal of Japan Society of Civil Engineers, Ser. G
(Environmental Research)*, *75*(6), II_273-II_284.
https://doi.org/10.2208/jscejer.75.6_II_273

Doidge, J. C., & Harron, K. L. (2019). Reflections on modern methods: Linkage
error bias. *International Journal of Epidemiology*, *48*(6), 2050-2060.
https://doi.org/10.1093/ije/dyz203

e-Stat. (n.d.). *Nation Survey on the State of Discharge and Treatment of
Municipal Solid Waste* (Statistics code 00650101). Portal Site of Official
Statistics of Japan. Retrieved July 10, 2026, from https://www.e-stat.go.jp/en/statistics/00650101

European Commission. (2017). *The role of waste-to-energy in the circular
economy* (COM(2017) 34 final).
https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52017DC0034

Fellegi, I. P., & Sunter, A. B. (1969). A theory for record linkage. *Journal
of the American Statistical Association*, *64*(328), 1183-1210.
https://doi.org/10.1080/01621459.1969.10501049

Foster, L., Haltiwanger, J. C., & Krizan, C. J. (2001). Aggregate productivity
growth: Lessons from microeconomic evidence. In C. R. Hulten, E. R. Dean, & M.
J. Harper (Eds.), *New developments in productivity analysis* (pp. 303-372).
University of Chicago Press.

Furubayashi, M. (2011). *Gomi shōkyaku hatsuden e no kitai* [Expectations for
power generation from waste incineration] [Presentation slides]. Japan Society
of Material Cycles and Waste Management.
https://jsmcwm.or.jp/mswi/files/2013/10/201111.pdf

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
arikata ni tsuite* [On the future of waste power generation].
https://www.jesc.or.jp/Portals/0/images/activity/pdf/gomihatsuden_houkokusyo.pdf

Japan Environmental Sanitation Center. (2024). *Kongo no gomi hatsuden no
arikata kenkyūkai: Dai 4-ki saishū hōkoku* [Study group on the future of waste
power generation: Final report of the fourth term].
https://www.jesc.or.jp/Portals/0/center/activity/saisei/2024gomisaishu.pdf

JFE Techno-Research. (2014). *Heisei 25-nendo haikibutsu hatsuden no kōdoka
oyobi baiden shien jigyō itaku gyōmu hōkokusho* [FY2013 commissioned report on
upgrading waste power generation and supporting electricity sales]. Ministry of
the Environment Japan. https://www.env.go.jp/recycle/report/h26-04/01.pdf

Kusube, T., & Kawai, K. (2021). Jinkō genshōka no kanengomi no kōiki shori to
shori hōshiki ni kansuru kentō [Wide-area treatment of combustible waste and
treatment methods under population decline]. *Proceedings of the 32nd Annual
Conference of the Japan Society of Material Cycles and Waste Management*,
105-106.
https://www.jstage.jst.go.jp/article/jsmcwm/32/0/32_105/_article/-char/ja/

Le, H. S., & Matsui, Y. (2018). Scenario analysis on greenhouse gas emission
for waste-to-energy alternatives in Japan. *Sustainability in Environment*,
*3*(1), 59-83. https://doi.org/10.22158/se.v3n1p59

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
https://www.env.go.jp/recycle/waste/3r_network/7_misc/koikika.pdf

Ministry of the Environment Japan. (n.d.). *Junkangata shakai keisei suishin
kōfukin seido no gaiyō* [Outline of the grant for promoting a sound
material-cycle society]. Retrieved December 26, 2026, from
https://www.env.go.jp/recycle/waste/3r_network/1_gaiyo/gaiyo_setsu.html

Ministry of the Environment Japan. (2009). *Ippan haikibutsu no haishutsu oyobi
shori jōkyō tō (Heisei 18-nendo jisseki) ni tsuite* [On the generation and
treatment of municipal waste: FY2006 results] (revised version of the June 2008
release). https://www.env.go.jp/recycle/waste_tech/ippan/h18/data/env_press.pdf

Ministry of the Environment Japan. (2017). *Ippan haikibutsu no haishutsu oyobi
shori jōkyō tō (Heisei 27-nendo) ni tsuite* [On the generation and treatment of
municipal waste, FY2015].
https://www.env.go.jp/recycle/waste_tech/ippan/h27/data/env_press.pdf

Ministry of the Environment Japan. (2018). *Kōkōritsu gomi hatsuden shisetsu
seibi manyuaru* [High-efficiency waste power generation facility development
manual] (Rev. ed.). https://www.env.go.jp/content/900534340.pdf

Ministry of the Environment Japan. (2019). *Jizoku kanō na tekisei shori no
kakuho ni muketa gomi shori no kōikika oyobi gomi shori shisetsu no shūyakuka
ni tsuite* [On wide-area processing and the consolidation of waste treatment
facilities for sustainable proper treatment] (Kanjun-Tekihatsu No. 1903293).
https://www.env.go.jp/hourei/11/000652.html

Ministry of the Environment Japan. (2024). *Chūchōki ni okeru jizoku kanō na
tekisei shori no kakuho ni muketa gomi shori no kōikika oyobi gomi shori
shisetsu no shūyakuka ni tsuite* [On wide-area processing and the consolidation
of waste treatment facilities for sustainable proper treatment in the medium
and long term] (Kanjun-Tekihatsu No. 24032923).
https://www.env.go.jp/content/000228517.pdf

Ministry of the Environment Japan. (2026a). *Ippan haikibutsu shori jittai
chōsa kekka* [General waste treatment survey results]. Retrieved July 10, 2026,
from https://www.env.go.jp/recycle/waste_tech/ippan/

Ministry of the Environment Japan. (2026b). *Ippan haikibutsu shori jigyō
jittai chōsa no kekka (Reiwa 6-nendo) ni tsuite* [On the results of the
municipal waste treatment survey, FY2024].
https://www.env.go.jp/content/000387426.pdf

Ministry of the Environment Japan. (2026c). *Nihon no haikibutsu shori, Reiwa
6-nendo ban* [Waste treatment in Japan, FY2024 edition].
https://www.env.go.jp/recycle/waste_tech/ippan/r6/data/disposal.pdf

Morioka, S., Fujiwara, T., & Tanaka, M. (2009). Evaluation of waste to energy
facilities in Japan: Electricity and energy balance based on analysis of
operation and maintenance data [in Japanese]. *Journal of Environmental
Conservation Engineering*, *38*(9), 624-632.
https://doi.org/10.5956/jriet.38.624

Motobe, W., & Sano, M. (2015). Waste energy recovery measures, including waste
power generation [in Japanese]. *Material Cycles and Waste Management
Research*, *26*(2), 97-104. https://doi.org/10.3985/mcwmr.26.97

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

Sasao, T. (2017). Haikibutsu shōkyaku shisetsu no netsuriyō oyobi hatsuden no
kōritsusei to sono kettei yōin [Efficiency of heat use and power generation at
waste incineration facilities and its determinants]. *Proceedings of the 28th
Annual Conference of the Japan Society of Material Cycles and Waste
Management*, 77-78.
https://www.jstage.jst.go.jp/article/jsmcwm/28/0/28_77/_article/-char/ja/

Sasao, T. (2018). How does municipal solid waste policy affect heat and
electricity produced by incinerators? *Detritus*, *2*, 133-141.
https://doi.org/10.31025/2611-4135/2018.13650

Seto, K. C., Davis, S. J., Mitchell, R. B., Stokes, E. C., Unruh, G., &
Ürge-Vorsatz, D. (2016). Carbon lock-in: Types, causes, and policy
implications. *Annual Review of Environment and Resources*, *41*(1), 425-452.
https://doi.org/10.1146/annurev-environ-110615-085934

Shino, Y. (2019). Toshi gomi shōkyaku shori shisetsu ni okeru hatsuden seiseki
no shisutemu kaiseki [System analysis of MSW incinerator power generation
performance]. *Journal of the Japan Society of Material Cycles and Waste
Management*, *30*, 113-121. https://doi.org/10.3985/jjsmcwm.30.113

Uno, S. (2015). Kōkōritsu hatsuden no tame no haikibutsu shori gijutsu no dōkō
[Trends in waste-to-energy technologies for high efficiency power generation].
*Material Cycles and Waste Management Research*, *26*(2), 114-119.
https://doi.org/10.3985/mcwmr.26.114

Unruh, G. C. (2000). Understanding carbon lock-in. *Energy Policy*, *28*(12),
817-830. https://doi.org/10.1016/S0301-4215(00)00070-7

Wooldridge, J. M. (2010). *Econometric analysis of cross section and panel
data* (2nd ed.). MIT Press.

Yeh, L.-T. (2020). Analysis of the dynamic electricity revenue inefficiencies
of Taiwan's municipal solid waste incineration plants using data envelopment
analysis. *Waste Management*, *107*, 28-35.
https://doi.org/10.1016/j.wasman.2020.03.040

# Appendix A. Model coding and focal estimates

## A.1 Coverage and component formulas

This appendix gives the formal definitions behind the coverage and component analyses.

For facility coverage by installed capacity and by electricity output:

\[
P_t^{K,\text{all}}=\frac{\sum_i I_{it}^{K}}{N_t},\qquad
P_t^{K,\text{active}}=\frac{\sum_i I_{it}^{K}I_{it}^{W}}{\sum_i I_{it}^{W}},
\]

\[
P_t^{G,\text{all}}=\frac{\sum_i I_{it}^{G}}{N_t},\qquad
P_t^{G,\text{active}}=\frac{\sum_i I_{it}^{G}I_{it}^{W}}{\sum_i I_{it}^{W}}.
\]

Here \(N_t\) is the number of records in year \(t\). The indicators
\(I_{it}^{K}\), \(I_{it}^{G}\), and \(I_{it}^{W}\) equal one when record \(i\)
reports installed electrical capacity, electricity output, or waste throughput
above zero, and zero otherwise.

For throughput and capacity coverage:

\[
P_t^{\text{throughput}}=\frac{\sum_i W_{it}I_{it}^{G}}{\sum_i W_{it}},\qquad
P_t^{\text{design}}=\frac{\sum_i C_{it}I_{it}^{K}}{\sum_i C_{it}}.
\]

The national split in Section 4.4 and Appendix B.3, where *valid* marks the records
described there, is

\[
\frac{\sum_i G_{it}^{\text{valid}}}{\sum_i W_{it}}
=\left(\frac{\sum_i W_{it}^{\text{valid}}}{\sum_i W_{it}}\right)
\left(\frac{\sum_i G_{it}^{\text{valid}}}{\sum_i W_{it}^{\text{valid}}}\right).
\]

The second factor follows the Section 3.5.1 identity, with each ratio taken
over yearly totals:

\[
\frac{\sum_i G_{it}^{\text{valid}}}{\sum_i W_{it}^{\text{valid}}}=0.024\,\frac{D_tF_t}{U_t},\quad
D_t=\frac{\sum_i K_{it}^{\text{valid}}}{\sum_i C_{it}^{\text{valid}}},\quad
F_t=\frac{\sum_i G_{it}^{\text{valid}}}{8.76\sum_i K_{it}^{\text{valid}}},\quad
U_t=\frac{\sum_i W_{it}^{\text{valid}}}{365\sum_i C_{it}^{\text{valid}}}.
\]

Table 9 reports each ratio of FY2024 to FY2005, inverted for utilization. A
factor's share of the rise is the logarithm of its ratio in Table 9 divided by
the logarithm of the total ratio.

The installed-capacity and capacity-factor models are

\[
\log K_{it}=\alpha_K+\mathbf{V}_{it}'\boldsymbol{\beta}_K
+\beta_{KC}\log C_{it}+\mathbf{T}_{it}'\boldsymbol{\eta}_K
+\lambda_t+\varepsilon_{Kit},
\]

\[
\log F_{it}=\alpha_F+\mathbf{V}_{it}'\boldsymbol{\beta}_F
+\beta_{FC}\log C_{it}
+\mathbf{T}_{it}'\boldsymbol{\eta}_F+\lambda_t+\varepsilon_{Fit}.
\]

Here \(\mathbf{V}_{it}\) holds the start-year cohort indicators,
\(\mathbf{T}_{it}\) holds furnace count and the furnace-group and
facility-group indicators, and \(\lambda_t\) is a fiscal-year indicator.
\(\mathbf{X}_{it}\) below holds the same variables for all four regressions. Table 7 uses this capacity-factor model. Table A.1 adds the term \(\beta_U U_{it}\).

With these common variables, the component regressions satisfy

\[
\log D_{it}=\mathbf{X}_{it}'\boldsymbol\gamma_D+e_{Dit},\quad
\log F_{it}=\mathbf{X}_{it}'\boldsymbol\gamma_F+e_{Fit},
\]

\[
\log U_{it}=\mathbf{X}_{it}'\boldsymbol\gamma_U+e_{Uit},\quad
\log Y_{it}=\mathbf{X}_{it}'\boldsymbol\gamma_Y+e_{Yit},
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

The three terms are the change within lineages observed in both years, the
contribution of appearing lineages, and the contribution of disappearing
lineages.

## A.2 Engineering outcome models

The engineering models use 6,511 records from 493 lineages and
lineage-clustered standard errors. Cohort contrasts use 2010 or later as the
reference. The shared controls are log processing capacity, furnace count,
furnace group, facility group, and fiscal-year indicators. Furnace group and
facility group together are the technology group of Section 3.5.2. The omitted
categories are fluidized-bed furnace, gasification/melting facility, and
FY2005; these are coding references rather than normative comparison standards.
In Table A.1 the capacity-factor model also includes waste-processing
utilization.

**Table A.1. Engineering model focal coefficients**

| Outcome | Term | Estimate | Clustered SE | 95% CI | $R^2$ |
|:--|:--|--:|--:|:--|--:|
| Log installed capacity (kW) | Before 1990 cohort | -1.565 | 0.084 | -1.730 to -1.399 | 0.786 |
| Log installed capacity (kW) | 1990-1999 cohort | -0.883 | 0.063 | -1.007 to -0.758 | 0.786 |
| Log installed capacity (kW) | 2000-2009 cohort | -0.267 | 0.043 | -0.352 to -0.183 | 0.786 |
| Log installed capacity (kW) | Log processing capacity | 1.532 | 0.044 | 1.447 to 1.617 | 0.786 |
| Log capacity factor | Before 1990 cohort | 0.302 | 0.042 | 0.220 to 0.384 | 0.339 |
| Log capacity factor | 1990-1999 cohort | 0.198 | 0.032 | 0.135 to 0.262 | 0.339 |
| Log capacity factor | 2000-2009 cohort | 0.015 | 0.029 | -0.042 to 0.072 | 0.339 |
| Log capacity factor | Log processing capacity | -0.116 | 0.024 | -0.162 to -0.070 | 0.339 |
| Log capacity factor | Waste-processing utilization | 1.695 | 0.126 | 1.448 to 1.942 | 0.339 |

Table A.1 reports the focal coefficients of two models: installed capacity, and
capacity factor with utilization added. The differences
behind the decomposition are in Tables 7 and 8. The coefficients for furnace
group, facility group, furnace count, and fiscal year adjust the comparison and
are not results of this thesis. Percentages in the main text are calculated
from unrounded coefficients, so converting the rounded values in Table A.1 can
differ in the last digit.

The capacity-factor results in Table A.1 differ from Table 7 because Table A.1
also holds utilization fixed. On that basis, capacity factors are 35.3% higher
in the pre-1990 cohort than in the newest (95% CI 24.6% to 46.8%) and 22.0%
higher in the 1990s cohort (14.4% to 30.0%). The 2000s cohort does not differ
clearly (+1.5%, -4.1% to +7.4%). This is not evidence of better operation,
because for the same output a smaller generator has a higher capacity factor.
Utilization is also one of the parts being compared, so Table 7 does not hold
it fixed.

## A.3 Checks on the cohort gaps

Table A.2 repeats the decomposition of Table 8 under ten checks. Each cell
gives the total gap from the 2010-or-later cohort and, in parentheses, the
generator-size part. The checks split the study period and weight each lineage
equally. They drop lineages with a narrow-margin link, lineages whose cohort
changes, lineages no longer in the sample in FY2024, and records from a
facility's own start year. They also apply the conservative and broad bounds of
Appendix B.2 and leave out generators of 500 kW or less. The capacity-factor
and utilization parts are not printed; in every row each is smaller in size
than the generator-size part. For the 2000s cohort the lead over the
capacity-factor part is not always statistically clear. It is 0.09 (95% CI
-0.03 to 0.21) without start-year records and 0.18 (-0.01 to 0.38) in
FY2005-FY2014. In that period the utilization part (-0.10) is almost as large
as the generator-size part (-0.11). With both restrictions together, which the
table does not show, the capacity-factor part is larger by 0.04 (-0.13 to
0.22). The gaps are smaller in FY2005-FY2014, when the 2010-or-later cohort has
only 102 records, 34 of them from a facility's own start year.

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
| Without start-year records | 6,330 | 476 | -1.27 (-1.56) | -0.71 (-0.88) | -0.29 (-0.26) |
| Conservative engineering bounds | 6,432 | 490 | -1.23 (-1.55) | -0.68 (-0.87) | -0.28 (-0.27) |
| Broad engineering bounds | 6,535 | 496 | -1.25 (-1.57) | -0.69 (-0.89) | -0.27 (-0.27) |
| Without generators of 500 kW or less | 6,338 | 473 | -1.13 (-1.44) | -0.56 (-0.75) | -0.23 (-0.22) |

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

Off-site heat supply was checked in two ways, using the reported use of waste
heat. Adding it to the models gives gaps of -1.23, -0.67, and -0.26. Among the
3,111 records that report no steam or hot water supplied off site, the gaps are
-1.17, -0.52, and -0.24. The generator-size parts are -1.40, -0.70, and -0.25.
The answers show only whether heat is supplied, not how much, so this check is
partial.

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
4. Records that match nothing start new lineages. New lineage IDs are built from
   the content of the record, not from its row order. Within a lineage, a new
   asset episode is created when reported start year changes materially in either direction, a
   mature record resets to a near-zero age, or a major name and configuration
   discontinuity appears.

The result contains 1,690 stable administrative lineages, called lineages in
the main text, and 1,767 asset episodes, with no duplicate lineage-year and no
history longer than the 20-year study window. The match audit classifies 15,324
records as code plus exact-name links, 274 as code with other supporting
evidence, 6,204 as exact-name links without code support, 101 as fuzzy-name
links without code support, and 1,690 as new lineage seeds.

Candidate links below the minimum score are excluded before assignment, as are
ambiguous links without an exact-name or official-code match. This removes
3,092 candidate links below the minimum score and 15,308 weak or ambiguous
ones. Sixteen accepted links, in 14 lineages, have only a narrow lead over the
next-best candidate but rest on strong evidence, and all 16 are flagged in the
output. The RQ2 analysis is repeated without any record from these 14 lineages.

Known difficult cases are built into automated tests. Three pairs that must
link and three pairs that must stay separate are checked directly, including
examples from the FY2019-FY2020 recoding and from earlier reuse of codes. The
procedure is also rerun after the rows are shuffled, and after an unrelated
artificial record is added in six prefectures with difficult or duplicate
records. The lineages and asset episodes must not change. These tests catch
programming errors. They do not prove that every link is right, so any result
that rests on a few lineages remains open to doubt. Uncertain links are flagged
so that results can be checked without them.

A blinded manual review of sampled links has been prepared but not carried out.
Such a review is an established way to assess linkage quality (Harron et al.,
2020). The review file contains the links around 35 of the 55 cases in which a
lineage first reports a generator (those with complete data for the year
before), all 16 uncertain links, and all 31 gap links. It also contains 50
FY2019-FY2020 links and a stratified sample of other accepted pairs. It hides
the match scores, the procedure's decisions, and the final lineage IDs. Under
the review plan, a second reviewer marks each pair as the same history, a
different history, indeterminate, or a probable reset. The answer key is then
opened and disagreements are resolved. This has not been done, so the lineages
have not been independently validated.

## B.2 Engineering plausibility bounds

The bounds are needed because some entries appear to be in the wrong unit.
Eleven records in FY2008 and FY2019 report output about 1,000 times too high.
With them, total generation in FY2008 would be 53 million MWh instead of about
7 million. Without them, the records reproduce the Ministry's published
electricity per tonne within 1% in 19 of the 20 years and within 2% in FY2008
(Ministry of the Environment Japan, 2009, 2017, 2026b).

The bounds screen out implausible records. They are not performance standards,
and they were not chosen to improve the estimates. The lower bounds remove
zeros and near-zero ratios, which do not describe a generator in normal annual
use. The upper bounds of 1.20 for capacity factor and utilization allow for
moderate mismatch in calendars, reporting, and denominators. Only 5 of the
6,511 retained records have a capacity factor above 1.00. The wide range for
generator size keeps real variation, and no record falls outside it. Some
unusual valid records may still be excluded, and some errors that look
plausible may remain.

The conservative bounds are 0.02-0.70 for gross MWh/t, 0.05-1.05 for capacity
factor, 0.05-1.10 for utilization, and 0.25-75 kW per t/day for generator size.
The broad bounds are 0.005-1.00, 0.01-1.50, 0.01-1.50, and 0.05-150. The
results are stable under the
conservative bounds and the broad ones: generator size remains the largest part of every
gap (Appendix Table A.2).

## B.3 Further checks: models, national split, and record links

Appendix Table A.2 reports the cohort gaps under each check, and generator size
is the largest part in all of them. The coefficient on log processing capacity
in the generator-size model is also similar across the checks. In the primary
sample it is 0.532, which is the installed-capacity elasticity of 1.532 minus
one. It is 0.474 in FY2005-FY2014, 0.577 in FY2015-FY2024, 0.520 under
conservative bounds, and 0.536 under broad bounds. Without the lineages that
have a narrow-margin link (6,450 records, 487 lineages) it is 0.533, and
without generators of 500 kW or less it is 0.411. Within asset episodes, higher
utilization still goes with a higher capacity factor. Across 5,794 pairs of
adjacent years in the same episode, without start-year records, 1% lower
utilization goes with a 1.0% lower capacity factor (SE 0.05). Gross MWh/t shows
no clear change (0.06% lower, SE 0.05). These checks do not resolve
simultaneous changes in throughput, maintenance, installed capacity, and
output.

Generator size also changes little within a lineage. The correlation between a
lineage's rank in one year and its rank in the next is 0.995 for generator
size, across 5,963 pairs from 470 lineages. It is 0.961 for gross MWh/t and
0.873 for capacity factor. The within-to-total variance ratios are 0.036 for
log generator size, 0.106 for log gross MWh/t, and 0.433 for log capacity
factor. Of the 173 lineages in the RQ2 sample in both FY2005 and FY2024 whose
reported start year moved by less than five years, 47 changed their generator
size by more than 5%. In 34 of the 47 it rose. The median change across the 173
is zero.

The national split in Section 4.4 uses the records with a generator,
throughput, and output whose gross MWh/t and capacity factor are inside the
Section 3.5.1 bounds. The RQ2 sample keeps 260 of the 267 such records in
FY2005. Three of the others report a start year after FY2005, and four have
utilization above 1.20. It keeps 401 of the 404 in FY2024, and the other three
report a start year after FY2024. Within the bounds, generation rises by 53%,
from 6.8 to 10.4 million MWh.

Using every record with throughput and output instead (274 and 410), generation
rises by 47%. Electricity per tonne of all waste is then 0.178 and 0.339 MWh, a
ratio of 1.90. Coverage is 43.7% of the rise, generator size 40.0%, utilization
22.9%, and capacity factor -6.6%. Other comparison years give the same two main
factors. With three-year averages, FY2005-FY2007 against FY2022-FY2024, the
ratio is 1.83 and the shares are coverage 41.6%, generator size 40.2%,
utilization 18.0%, and capacity factor 0.2%. Starting from any single year
between FY2006 and FY2010, coverage is 40.8% to 43.0% of the rise to FY2024 and
generator size 35.1% to 39.8%. The other two parts vary more, because both
ratios fell between FY2005 and FY2009, and by FY2024 only the capacity factor
had partly recovered. Capacity factor supplies -3.8% to 16.4% and utilization
4.4% to 22.1%. Their sum is 15.6% from FY2005 and 18.3% to 21.8% from the later
years.

The share of a rise that comes from turnover depends on the reference used. The
method of Section 4.2 compares appearing and disappearing lineages with the
lineages observed in both years, in the same year. Two other common methods,
both described by Foster et al. (2001), compare them with the whole fleet of
the first year or with the average of the two years. For the national figure
the three shares are 55.0%, 70.4%, and 69.7%. For throughput coverage they are
66.6%, 78.3%, and 77.7%, and for generator size 70.4%, 83.0%, and 78.2%.
Disappearing lineages generated 0.107 MWh per tonne of waste in FY2005, against
0.460 for appearing ones in FY2024. The lineages observed in both years rose
from 0.202 to 0.277, mainly because their waste fell by 24% while their
generation rose by 5%.

Section 4.2 counts first operating years by asset episode, because a rebuilt
facility can keep its lineage. The 175 episodes have a processing capacity of
100 t/day or more and a reported start year of 2005 or later. Their first
record with waste falls within one year of that start year. The other counts
there are by lineage. Of the 152 lineages that did not generate in FY2005, 140
do not report a start year at least five years later in FY2024, and 13 of those
140 generate. Over all 20 years and all sizes, 55 of the 1,223 lineages first
observed without a generator later reported one. By their reported start years
and waste records, 20 of these were new facilities recorded before their
generator was, and 12 were rebuilt. Of the other 23, 16 added a generator of
350 kW or less.

The 56 places in Section 4.2 are municipality codes where two reports fall
together. A lineage reported as closed last processed waste between three years
before and one year after a new facility of 100 t/day or more first did. The
new one was reported as new and gives a start year of 2006 or later. The Tokyo
special wards, which run many facilities under one code, are left out. In 51 of
the 56 places a closed facility was also of 100 t/day or more. With new
facilities of 70 t/day or more there are 68 such places, and the number with a
generator rose from 18 to 65. Below 70 t/day there are 21, and it went from one
to none. By comparison, facilities of 100 t/day or more that ran without a
generator, and were not rebuilt, reported one the next year in 19 of 4,543
annual records (0.4%). A shared code does not prove that one facility replaced
the other.

The comparison with the Ministry's count in Section 3.4 works as follows. Of
the 1,014 records in FY2024, 22 are reported as closed and one more was set up
by a prefecture, which leaves 991. Of these, 413 report installed electrical
capacity, and two more are lines that share the generator of a third line at
the same site, which gives 415. The number reporting some use of waste heat,
710, also matches. The same rule gives the published number of facilities in
every year from FY2015 to FY2024, once nine empty rows left by ownership
transfers in FY2015 are removed. The workbooks mark no closures before FY2007,
so none could be removed from FY2005. Without the 22, the rise since FY2005
would be 20.0 points instead of 19.5, and the part from lineages observed in
both years 2.7 points instead of 2.2.

The possible missed links in Section 4.2 pair an appearing lineage with a
disappearing one. Both are in the same prefecture and report the same start
year and furnace count. Their processing capacities are within 2%, and the
first record of one comes one to four years after the last record of the other.
The search finds 33 pairs. In 25 of them the municipality code also changed, as
a municipal merger would cause. The same search with start years shifted by two
or three years finds at most two pairs. Joining the 33 pairs gives 765 lineages
in both years, 249 appearing, and 553 disappearing. The 19.50-point rise then
splits into 2.35, 9.23, and 7.92 points. None of the 33 pairs carries a report
of a new facility or a closure.

This search misses facilities whose old and new rows appear in the same year.
Allowing that adds eight pairs: six Osaka facilities that moved to another
public body in FY2015 and two Iwate facilities in FY2011. In each case the old
row reports no waste in that year. In 40 of the 41 pairs the start year is
before 2005. Joining all 41 pairs gives 773 lineages in both years, 241
appearing, and 545 disappearing, and the rise splits into 2.20, 8.78, and 8.52
points. Of the 241, 219 (90.9%) were reported as new. Of the disappearing
lineages last seen from FY2009 on, 418 of 463 (90.3%) were reported as closed.
The pairs have not been reviewed, so the main results keep the original links.

The second linkage gives each candidate pair a match probability (Fellegi &
Sunter, 1969). It compares names, municipality, start year, capacity, furnace
count and type, operating mode, facility type, and throughput. It uses the
official code only within one coding period, and it never uses the generator.
In the main version, a facility whose start year shows a rebuild counts as new
unless its capacity and furnace count are unchanged. At a probability of 0.90
or more it gives 1,678 histories. Of the links between adjacent years, 99.7%
agree with the main linkage in both directions.

The rise then splits into 0.8, 9.5, and 9.2 points. The first part is below 2.2
mainly because rebuilt facilities are split in two. Of the 29 lineages that
gained a generator, the second linkage splits 12, and 11 of these were rebuilt.
A stricter version gives 0.2 points for lineages observed in both years, and a
looser one without the rebuilding rule gives 1.3. This is a second method on
the same records, not an independent validation.

The search cannot find a site rebuilt under a new start year, and the second
linkage finds few. As an extreme case, each appearing lineage can be paired
with a disappearing one in the same municipality, by the nearest processing
capacity. This gives 138 pairs. If every pair were one rebuilt site, lineages
in both years would supply 9.9 of the 19.5 points. A shared municipality is
weak evidence, and sites whose municipality code changed in a merger are not
paired. The figure is therefore neither an estimate nor a strict upper limit.

## B.4 Source workbook provenance

For each year, the processing code reads the first sheet of the workbook and
finds the header among the first six rows by searching for known Japanese
column names. The provenance audit records all 20 workbooks, their filenames,
byte sizes, 256-bit Secure Hash Algorithm (SHA-256) hashes, parsed sheet names,
detected header rows, and final field mappings. The files total 15,158,836
bytes and have 20 distinct hashes. The code looks for 19 standardized fields.
It finds 17 in the workbooks before FY2018 and all 19 from FY2018 onward, when
electricity sold and sales revenue first appear. Electricity supplied outside
the facility is not one of the 19 and is reported only from FY2009. The
facility-change field is not one of them either, and a separate check reads it.
No consistent series of net export can be built, which is one reason the thesis
analyzes gross generation. The original download timestamps were not recorded,
so the hashes identify the files used in this study but do not reconstruct the
publisher's full file history.

# Appendix C. Closest studies

Table C.1 sets the closest studies beside this thesis (Section 2.5).

**Table C.1. Closest studies and how this thesis differs**

| Study | Unit and period | Main outcome | How facilities are followed | What this thesis does differently |
|:--|:--|:--|:--|:--|
| Cui et al. (2026) | 975 Chinese facilities and 2,151 incinerators; 2023 operations and scenarios to 2035 | Efficiency hierarchy and optimization | Facility and line database; facility histories are not the aim | Examines size differences in Japan without an optimization model |
| Liu et al. (2025) | Chinese waste-to-energy facilities, 2000-2020 | Effectiveness versus expansion | Facility-level database; change through facility turnover is not the aim | Separates the spread of generators from the waste covered |
| Han et al. (2025) | 876 Chinese incineration plants | Environmental and economic performance over the life cycle | Life cycle assessment; facility histories are not the aim | Keeps electricity results apart from life-cycle outcomes, which are not observed |
| Morioka et al. (2009) | 293 generating facilities in Japan (260 with FY2003 data) and national totals to FY2006 | Planned generator output, electricity generated, and energy used | One operating year, grouped by size and start period | Adjusts for facility size, follows facilities to FY2024, and separates generator size from capacity factor |
| Sasao (2018) | 635 Japanese incinerators, 2007-2015 | Policy, technology, and age effects on heat and electricity | Repeated facilities; code breaks not addressed | Links lineages across the code breaks |
| Shino (2019) | 22 Tokyo incinerators, FY2012-FY2017 | Gross thermal efficiency and its factors; generation per waste input | Operating facilities followed by year | Decomposes gross MWh/t for the national fleet, where thermal data are incomplete |
| Chen et al. (2012); Yeh (2020); Sasao (2017) | Operating incineration facilities in Taiwan and Japan | Efficiency scores against the best performers | Facilities compared within performance samples | Splits the gap into generator size, capacity factor, and utilization, which one score does not separate |
