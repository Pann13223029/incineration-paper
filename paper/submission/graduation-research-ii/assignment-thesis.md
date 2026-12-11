---
title: "Coverage and Generator Sizing"
subtitle: "Electricity Recovery in Japan's Municipal Incinerator Fleet, FY2005–FY2024"
author:
  - Pann Phetra
  - "Student ID: 13223029"
  - "Supervisor: Prof. Han Ji"
  - College of Sustainability and Tourism
  - Ritsumeikan Asia Pacific University
date: "11 December 2026"
---

# Abstract

Facility counts can misdiagnose electricity recovery when they collapse fleet
coverage and engineering performance into one statistic. This thesis
deterministically links 23,593 Japanese municipal-incinerator records from
fiscal year (FY) 2005 to FY2024 into 1,690 stable administrative lineages. In
FY2024, 41.1% of records reported installed electrical capacity, yet
positive-output facilities handled 80.1% of recorded waste throughput and
installed-capacity facilities represented 70.5% of processing design capacity.
The all-record installed-capacity share rose by 19.5 percentage points from
FY2005 but by only 2.2 points among 732 lineages observed at both endpoints; an
exact decomposition attributes the rest to appearing and disappearing records.
Among 6,511 engineering-valid generator-years, adjusted installed capacity was
79.1%, 58.6%, and 23.5% lower in pre-1990, 1990s, and 2000s start-year cohorts
than in the 2010-or-later cohort, while annual capacity-factor proxies were not
uniformly lower; these cohort gaps combine design vintage, ageing, and survival.
Installed sizing was the largest accounting component of each older cohort's
gap in gross generation per tonne. The contribution is a two-margin national
diagnosis of coverage and generator sizing; it does not identify physical
projects or causal effects.

**Keywords:** municipal solid waste, incineration, waste-to-energy, Japan,
generator sizing, capacity factor

# 1. Introduction

Japan's municipal waste system relies extensively on incineration for volume
reduction and hygienic treatment. Electricity recovery can use part of the heat
released during combustion, but it does not by itself make incineration
preferable to prevention, reuse, or recycling. Its value depends on plant
design, waste properties, energy use, and the wider waste and electricity
systems (Astrup et al., 2009, 2015; Brunner & Rechberger, 2015; European
Commission, 2017). Japan-specific work likewise extends beyond a binary label
of whether a plant generates electricity (Uno, 2015; Tabata & Tsai, 2016;
Yamada et al., 2023).

The Ministry's FY2024 national summary reports 415 electricity-generating
facilities among 991 incineration facilities, or 41.9% (Ministry of the
Environment Japan, 2026). That published context is distinct from this thesis's
analytical measure: 417 of 1,014 retained FY2024 facility records report
positive installed electrical capacity, or 41.1%. The numerator definition and
record denominator differ, so the official ratio is not substituted into the
analytical calculations.

The most visible national statistic is often a facility count. Yet a small
intermittent facility and a large continuous facility each contribute one unit,
despite handling different waste volumes. A count describes how widely
equipment appears across records, not how much waste passes through generating
facilities or where processing capacity is located. Those are distinct coverage
questions.

A second problem arises in facility histories. The workbooks lack a reliable
identifier over the full period: codes are absent in FY2010-FY2012 and fully
change between FY2019 and FY2020. Treating them as persistent keys would make
continuing facilities look new and distort any comparison of the same
facilities over time.

A third problem concerns gross electricity divided by throughput. This gross
megawatt-hours-per-tonne (MWh/t) ratio combines generator size relative to
processing capacity, annual use of
installed electrical capacity, and waste loading. Treating it as an independent
operating measure can make a design-cohort difference look operational.

This thesis addresses these problems in one national facility-level study. It
reconstructs stable administrative lineages before comparing facilities over
time, separates facility participation from waste-volume and design-capacity
coverage, and decomposes gross generation intensity into observable engineering
components. The aim is descriptive and diagnostic. Its primary
contribution is a two-margin diagnosis: coverage separates equipment counts
from covered activity, and components separate installed generator design from
annual use.

## 1.1 Research questions

The two research questions (RQs) are:

> **RQ1: Coverage and fleet composition.** How did the share of facility
> records reporting installed electrical-generation capacity evolve from
> FY2005 to FY2024, and how does that count-based measure compare with the share
> of recorded waste throughput handled by positive-output facilities and the
> share of waste-processing design capacity located at installed-capacity
> facilities? How much of the endpoint change remains among administrative
> lineages observed in both endpoint years?

> **RQ2: Installed design and annual use.** Among engineering-valid
> operating-generator years, how do raw installed electrical capacity and annual
> electrical capacity factor differ across reported facility start-year cohorts
> after observed controls? Under a common control design, what are the relative
> accounting components of cohort differences in gross MWh/t?

The sequence matters. RQ1 establishes the denominator problem at fleet level.
RQ2 begins only after positive throughput and gross output are observed, and
asks what produces differences within the generating segment. Figure 1 shows
the annual count, throughput, and design-capacity coverage measures that anchor
this sequence.

First reported generation at an existing facility is not modeled. It occurred
only 55 times among lineages observed without generation over twenty years, and
the endpoint comparison in Section 4.1 shows that such within-lineage
conversion added little to the national rise; it is left for future work.

![Figure 1. Annual electricity-recovery coverage among retained Japanese municipal-incinerator records, FY2005-FY2024. "Facilities" is the share of records reporting positive installed electrical capacity; "Throughput" is the share of annual waste processed at records reporting positive electricity output; and "Capacity" is the share of total waste-processing design capacity at records reporting positive installed electrical capacity. These three denominators answer different questions and are not interchangeable.](../../figures/figure1_two_part_framework.png)

## 1.2 Thesis objectives and significance

The thesis has three linked objectives. First, it establishes a reproducible
longitudinal facility record before comparing facilities over time. This is
necessary because the official identifiers do not provide an uninterrupted key
over the study period. Second, it compares three fleet-coverage denominators
rather than allowing the facility count to stand for the whole system. Third,
it decomposes gross generation per tonne into generator design intensity,
electrical capacity factor, and waste-processing utilization. The objectives
therefore progress from data identity, to fleet description, and finally to
conditional engineering structure.

The significance is threefold. Academically, the thesis shows how coverage and generator performance can be studied together without collapsing
their different denominators and comparison populations, and why identity
reconstruction is part of the research design. Practically, it tells national
and municipal decision-makers whether low participation by count also means low
coverage of waste activity and whether a gross-output difference reflects
generator size or annual use. Socially, it keeps electricity recovery within the
waste hierarchy. Section 5.3 returns to each implication after the results.

The remainder of the thesis is organized as follows. Section 2 reviews
research on waste-to-energy within the waste hierarchy, Japan's municipal
context, the measurement of energy-recovery performance, and infrastructure
persistence, and identifies the research gap. Section 3 describes the data, the
reconstruction of facility lineages, and the methods used for each research
question. Section 4 reports the results for RQ1 and RQ2 in turn. Section 5
interprets the findings and discusses their implications and limitations.
Section 6 concludes. Appendix A gives the formal model definitions and coefficient tables, and
Appendix B documents the lineage algorithm, engineering bounds, and additional
component diagnostics.

# 2. Literature Review

## 2.1 Waste-to-energy within the waste hierarchy

Waste-to-energy (WtE) is not a single environmental outcome. It is a family of
thermal-treatment arrangements that can provide waste-disposal service, recover
electricity or useful heat, and produce emissions and residual materials at the
same time. Reviews therefore evaluate incineration within material-flow,
life-cycle, energy-system, and waste-hierarchy boundaries rather than by
electricity output alone (Astrup et al., 2009, 2015; Brunner & Rechberger, 2015;
Lombardi et al., 2015; Münster & Meibom, 2010). The environmental value assigned
to recovered energy can change with waste composition, the energy displaced,
plant configuration, treatment alternatives, and the boundary chosen for
analysis.

This wider framing is especially important for a study of an incineration-heavy
system. Comparative policy research places prevention, reuse, and material
recycling ahead of disposal, while recognizing energy recovery as one possible
function of residual-waste treatment (European Commission, 2017; Sakai et al.,
2011). Increasing electricity recovery is therefore not equivalent to improving
the whole waste system. More generation could reflect better use of unavoidable
combustion heat, but it could also coexist with high residual-waste throughput.
The appropriate interpretation depends on which question is being asked.

This thesis deliberately conditions on the observed Japanese incineration fleet.
It asks how electricity recovery is distributed within that fleet, not whether
incineration should replace prevention or recycling.

## 2.2 Japan's municipal transition and operating context

Japan's municipal solid-waste system combines national policy with local
implementation. Municipal instruments can alter the quantity and composition of
residual waste before it reaches an incinerator. For example, Japanese
unit-charging programs have been studied as waste-reduction and recycling
measures, with effects depending on program design and complementary
collection arrangements (Sakai et al., 2008). This means that annual incinerator
throughput is not simply an engineering input: it is partly the downstream result
of local waste-management choices that are not fully observed in the facility
workbooks.

Within the treatment stage, prior Japan-focused research examines several
different margins. Uno (2015) describes technical developments associated with
higher-efficiency power generation. Tabata and Tsai (2016) examine heat supply
and the local constraints on using recovered heat. Sun et al. (2018) show through
a Tokyo case that energy recovery can be considered within an integrated urban
waste-management network rather than at one plant in isolation. Sasao (2018)
uses repeated facility observations to study how municipal solid-waste policy
relates to heat and electricity output. Shino (2019) examines generation
performance relative to waste input, while Yamada et al. (2023) place the sector
within longer-run Japanese decarbonization scenarios.

The institutional setting also changed during the observation window. The
Ministry maintains a high-efficiency waste-power facility development manual that
linked facility support requirements to power-generation performance and
published technical guidance for plant planning (Ministry of the Environment Japan, 2018). The Great East Japan Earthquake and Fukushima Daiichi accident in
March 2011 then changed the national energy-policy context. Japan's feed-in
tariff (FIT) system began in July 2012, and waste-derived biomass electricity was
among the eligible renewable categories (Agency for Natural Resources and
Energy, 2017; Sasao, 2018). In FY2014, the Ministry also offered capital support
for high-efficiency waste-heat recovery and waste-derived biomass generation
(Ministry of the Environment Japan, 2014).

These milestones make calendar time substantively relevant, but they do not
create a causal research design in this thesis. The annual workbooks do not
identify whether a facility received a subsidy, obtained FIT accreditation,
changed its electricity contract, or invested because of the post-2011 energy
shock. The analysis therefore does not treat FY2011 or FY2012 as an exogenous
breakpoint or estimate a Fukushima or FIT effect.

Facility scale has also been an explicit policy target. In 1997 the Ministry of
Health and Welfare asked every prefecture, mainly to cut dioxin emissions, to
group municipalities into blocks able to run continuous incinerators of 300
t/day or more, with 100 t/day as the minimum, and noted that continuous
operation allows efficient power generation (Ministry of Health and Welfare
Japan, 1997). The Ministry of the Environment renewed the policy in 2019,
reporting that incinerators fell from 1,769 in FY1998 to 1,120 in FY2016 while
average capacity rose from 109 to 161 t/day (Ministry of the Environment Japan,
2019). Consolidation is therefore a likely contributor to the fleet turnover
examined in RQ1. The thesis treats it as
context, not as an estimated effect.

Scale is important in this literature, but it is not a complete decision rule.
Large, continuously operated plants can support steam conditions and generating
equipment that are difficult to reproduce at small sites. Yet a heat-balance case
study by Yoshida et al. (2018) identifies technically possible recovery options
for a small Japanese facility and separately examines their costs and benefits.
The relevant question is therefore not simply whether a small plant lacks a
generator. Feasibility can also depend on waste supply, technology, capital and
operating costs, grid connection, heat demand, and regional coordination.

Japanese design guidance makes the role of scale explicit. The Ministry's
high-efficiency waste-power manual ties grant support to a minimum
power-generation efficiency that rises with plant size, from 12% at 100 t/day
or less to 17% at 200-300 t/day, 23% at 1,000-1,400 t/day, and 25% above 1,800
t/day, because smaller turbine generators are less efficient (Ministry of the
Environment Japan, 2018). The same manual notes that boilers were almost always
designed for steam at 3 MPaG and 300 °C or below until around 2000, after which
improved boiler design and superheater materials made 4 MPaG and 400 °C the
norm, a change expected to raise generation efficiency by 1.5-2.5 percentage
points. Uno (2015) reports the fleet-level result: the average generation
efficiency of all facilities was about 11.9%, whereas facilities due for
completion in the following five years averaged 20% or more. Scale is
nevertheless not a fixed threshold. Arai (2015) describes plants of about 100
t/day or less, once considered too small for high-efficiency generation,
reaching 10-19% efficiency in projects built or planned between 2013 and 2016,
which the author attributes to competitive bidding and design-build-operate
contracts. Together these sources imply that newer plants should carry larger
generators relative to their processing capacity because design standards rose,
not because the same equipment is run harder.

The national administrative panel used here does not consistently observe those
project-level factors. It can show which reported facility profiles are covered
by generation and how generator design differs across cohorts, but it cannot
identify why a municipality made a particular investment.

## 2.3 Measuring coverage, performance, and efficiency

The literature also shows why the word *efficiency* requires qualification.
Thermal-treatment reviews compare technologies using electrical, thermal, or
combined energy performance and sometimes life-cycle measures (Astrup et al.,
2015; Lombardi et al., 2015). The European Union's R1 energy-recovery formula
uses a defined accounting boundary (Grosso et al., 2010).
Facility benchmarking studies may instead estimate technical or revenue
efficiency relative to observed peers (Chen et al., 2012; Yeh, 2020). These are
not interchangeable quantities.

The Ministry workbooks report installed electrical capacity, annual gross
electricity generation, waste-processing design capacity, and annual throughput.
They do not provide a complete and consistent series for net export, internal
electricity use, useful heat delivery, lower heating value, steam conditions,
operating cost, or emissions. Gross megawatt-hours per tonne (MWh/t) is therefore
observable, but it is not a direct thermal-conversion efficiency. Shino (2019)
similarly treats generation relative to waste input as informative while noting
that a thermal interpretation requires calorific-value information.

Measurement also changes the apparent reach of energy recovery. A facility-count
share weights a small and a large plant equally. A throughput share weights each
plant by the tonnes it actually processes. A design-capacity share weights its
nominal daily waste-processing capacity. None is inherently the correct
denominator for every purpose. Used together, however, they reveal whether
generation is diffuse across facilities or concentrated where most waste is
processed and capacity is installed.

The present design consequently separates two estimands. Fleet coverage is an
annual ratio whose denominator is facilities, tonnes, or waste-processing
design capacity. Generator-component estimates are conditional associations
among positive-throughput, positive-output generator-years that pass stated
engineering checks. A coefficient from the generator frame cannot explain why a
facility lacks a generator, and a facility participation rate cannot describe
the share of waste processed with electricity output.

This separation permits a low count share and high throughput share to be true
simultaneously. It also permits newer cohorts to report higher gross MWh/t
because of larger generators even when older generators do not have lower annual
capacity factors. Section 3 states the exact identity used to distinguish those
components.

## 2.4 Infrastructure turnover, vintage, and persistence

Incinerators are long-lived infrastructure embedded in municipal organizations,
regulation, collection systems, energy networks, and local service obligations.
Socio-technical research distinguishes a technology from the wider system of
actors, rules, users, and material arrangements that supports it (Geels, 2004).
Carbon lock-in research likewise explains how long-lived capital and
institutional interdependence can make infrastructure pathways persistent
(Seto et al., 2016; Unruh, 2000). These perspectives make age, cohort, and
continuity relevant, but they do not establish that every old incinerator is
technically or politically locked in.

This thesis uses that literature as a conceptual warning rather than a tested
causal theory. The workbooks do not observe investment deliberations, sunk
costs, procurement contracts, or political opposition. They also do not show
whether first reported generation was installed through an in-place retrofit, a
furnace replacement, a wider site redevelopment, or correction of a previous
record. Accordingly, the longitudinal unit is called a stable administrative
lineage, and large configuration changes create separate asset episodes.

This distinction explains why identity reconstruction is substantive. If a
national recoding is mistaken for facility replacement, apparent entry and exit
events will be manufactured by the database. If all records sharing a site name
are forced into one permanent asset, genuine replacement may be hidden. The
lineage and episode sensitivity analyses translate the general infrastructure
literature into a testable question: how much does the endpoint comparison
depend on the continuity definition?

Record-linkage research treats this risk formally. In the probabilistic
framework of Fellegi and Sunter (1969), each pair of records is classed as a
link, a non-link, or a possible link, with the acceptable rates of false links
and missed links chosen in advance. Whatever the method, linkage errors can
enter an analysis as missing data, measurement error, or an unrepresentative
sample, and so bias its results (Doidge & Harron, 2019; Harron et al., 2020).
Because no labeled training data exist for these workbooks, this thesis uses
transparent deterministic rules and makes linkage error testable instead: known
difficult links are checked directly, uncertain links are flagged, and results
are re-estimated without them (Section 3.2).

Persistence also has a fleet-level counterpart. Existing energy infrastructure
commits future outcomes for decades because capital is used until it is retired
(Davis et al., 2010). If a plant's generator size is largely fixed when it is
built, the fleet's generating capacity changes mainly as plants are replaced
rather than as existing plants are modified. Research on industry dynamics
formalises this distinction by splitting an aggregate change into change within
continuing units and the contributions of entering and exiting units; in US
manufacturing, entry and exit are a significant source of aggregate change
(Foster et al., 2001). The Japanese fleet gives reason to expect a similar
pattern. A 2014 study group of the Japan Environmental Sanitation Center found
that even plants of 100-300 t/day, the most common size, were only about
one-third generating, while plants under 100 t/day, about half of all
incinerators, hardly generated at all (Japan Environmental Sanitation Center,
2014). Where generation is concentrated in large plants and consolidation
removes small ones, coverage can rise through turnover with little change
inside continuing plants. Whether it did is an empirical question that can only
be answered by following the same facilities across the coding breaks.

## 2.5 Methodological comparators and adaptation

High-profile studies supply research logic, not a ready-made model. Cui et al.
(2026) foreground facility hierarchy, Liu et al. (2025) emphasize effectiveness
over expansion, and Han et al. (2025) place recovery beside other sustainability
dimensions. This thesis asks where hierarchy appears in Japan without estimating
an optimization frontier, city energy-carbon system, or pollutant outcomes.

Sasao (2018) supports repeated Japanese facility observations and explicit
output questions. Shino (2019) makes generation relative to waste input an
important observable. This thesis retains that observable but treats it as an
accounting intensity requiring decomposition.

Chen et al. (2012) and Yeh (2020) motivate separating activities within
operating plants. This study uses component regressions because the available fields do not support a comparable network or
revenue frontier across all years. Table 1 summarizes how each comparator is adapted.

**Table 1. Comparator gap matrix and transparent method adaptation**

| Comparator | Unit and time structure | Primary outcome | Longitudinal identity treatment | Gap retained for this thesis |
|:--|:--|:--|:--|:--|
| Cui et al. (2026) | 975 Chinese plants and 2,151 incinerators, centered on 2023 operations with scenarios to 2035 | Energy-efficiency hierarchy and optimization | Plant/line operational database; facility histories are not the target | Test where hierarchy appears in Japan without importing an optimization frontier |
| Liu et al. (2025) | Chinese urban waste-energy-carbon systems | Effectiveness relative to continued capacity expansion | City-system development, not administrative facility linkage | Distinguish equipment diffusion from covered waste activity |
| Han et al. (2025) | Chinese incineration configurations and recovery outcomes | Pollutant control and resource recovery | Configuration comparison, not national lineage reconstruction | Keep electricity results separate from unobserved pollutant and lifecycle outcomes |
| Sasao (2018) | Repeated Japanese incinerator observations | Policy, technology, heat, and electricity associations | Facility repetition is used, but coding-regime breaks are not addressed | Reconstruct transparent administrative lineages and follow them across coding breaks |
| Shino (2019) | 22 Tokyo incinerators, FY2012-FY2017 | Generation relative to waste input and combustion conditions | Operating-plant comparison rather than national transitions | Decompose gross MWh/t instead of treating it as one independent score |
| Chen et al. (2012); Yeh (2020) | Operating incineration plants | Multi-activity technical or revenue performance | Persistent plant heterogeneity is modeled within performance samples | Use observable components because consistent cost and frontier inputs are unavailable |

The adaptation changes the unit and estimands to fit Japanese administrative
data. Cui et al. supply the hierarchy logic, Sasao supplies the closest
Japan-wide repeated-facility precedent, Shino supplies the transparent gross
generation-per-input measure, and component-performance studies supply the
reason to separate activities. This thesis does not copy their outcome models.
It reconstructs the longitudinal comparison population first and then asks
questions that those designs leave unresolved.

## 2.6 Synthesis, research gap, and contribution

The reviewed literature provides strong but separated accounts of the problem.
Waste-system studies define environmental and hierarchy boundaries. Japan
studies document policy, technology, heat use, integrated recovery, and
facility-level output. Performance studies distinguish engineering indicators
from peer-relative efficiency. Transition research explains why infrastructure
continuity and institutional context may matter. Close empirical comparators
show the value of repeated facility observations and decomposition. Each strand
answers a necessary part of the problem, but their units and outcomes differ.

The novelty claim is substantive before it is procedural. First, a facility
count understates how much observed activity is already covered: the all-record
participation rate remains below one half even though positive-output facilities
process most recorded waste. The much smaller increase among endpoint-common
lineages is consistent with a substantial contribution from changing observed
fleet composition rather than widespread within-lineage conversion.
Second, the apparent start-cohort hierarchy in gross MWh/t is expressed
in a pattern consistent with a substantial installed-sizing contribution rather
than uniformly better annual use. These two reinterpretations change what the
familiar national statistics mean.

Within the literature reviewed for this thesis, the integration claim is
that these reinterpretations have not been connected for Japan over
FY2005-FY2024 using deterministically reconstructed lineages across coding breaks, denominator-matched
coverage, and an exact engineering identity.
This is not a systematic-review claim and does not assert that record linkage,
coverage ratios, or component identities are individually new.
Sasao (2018), Shino (2019), and the recent methodological comparators establish
the foundations; the contribution is the resulting diagnosis under one traceable set
of estimands.

# 3. Methodology

## 3.1 Source workbooks and recoverable provenance

The source is the Ministry of the Environment Japan General Waste Treatment
Survey facility workbook series, also distributed through the Japanese official
statistics system (e-Stat, n.d.; Ministry of the Environment Japan, 2026). The
study covers 20 fiscal years, FY2005-FY2024. For each year, the data-processing procedure
reads the first workbook sheet and searches the first six spreadsheet rows for
recognized Japanese header terms. The resulting standardized fields include
facility and municipality information, reported start year, waste-processing
design capacity, annual throughput, furnace and facility attributes, installed
electrical capacity, and gross electricity generated.

Appendix B.4 records each workbook's hash, header row, and field mapping. Sold-electricity and sales-revenue fields are missing for FY2005-FY2017, one reason the outcome is gross generation rather than net export or revenue.

Parsing yields 23,599 raw rows. Six rows are exact duplicates of another source
record and are collapsed before identity resolution, leaving 23,593 unique
facility-year records. Derived age is fiscal year minus reported start year.
Thirty-six source ages are missing and 355 are negative. Negative values are
converted to missing for age-dependent analysis rather than set to zero.
Waste-processing utilization is annual throughput divided by 365 times design
capacity. Installed generation is indicated by reported electrical capacity
greater than zero.

## 3.2 Stable administrative lineages and asset episodes

Official facility codes cannot support the longitudinal design by themselves.
All 3,716 rows in FY2010-FY2012 lack a code. Between FY2019 and FY2020, both
years contain codes, yet the sets have zero overlap. The latter break is a
complete recode, not evidence that the entire fleet was replaced. Across that
transition, the identity resolver restores 1,064 adjacent-year lineage links,
equivalent to 97.3% of FY2019 records. Across the longer FY2009-FY2013 bridge,
882 official codes overlap while 1,135 stable lineages are linked.

The resolver therefore constructs a *stable administrative lineage*: a sequence
of records judged to describe the same continuing administrative facility or
site history, not a claim that ownership, buildings, or equipment remain
unchanged. The deterministic algorithm normalizes names and identifiers,
collapses exact duplicates, compares records only within prefecture using name,
municipality, start year, capacity, furnace count, facility type, and official
code, resolves adjacent years before short gaps, and assigns links one-to-one.
Large reported configuration changes within a lineage start a new asset
episode. The result contains 1,690 stable administrative lineages and 1,767
asset episodes. Sixteen accepted links, spanning 14 lineages, have a low
matching margin but strong evidence; the component analyses
therefore include identity-certain sensitivities that exclude all 14 lineages.
Appendix B gives the full algorithm, match-audit counts, executable tests, and
the blinded clerical-review packet, whose independent completion remains
outstanding.

## 3.3 Analytical frames and estimands

The two RQs use related but non-identical samples. Table 2 prevents their
denominators from being blended.

**Table 2. Analytical frames after identity and data-quality checks**

| Frame | Facility-year rows | Stable lineages | Estimand |
|:--|--:|--:|:--|
| Full administrative panel | 23,593 | 1,690 | Annual facility, throughput, and design-capacity coverage |
| Positive-throughput, positive-output generators | 6,660 | 504 | Descriptive operating-generator frame |
| Engineering-valid component model | 6,511 | 493 | Conditional generator-component associations |

## 3.4 RQ1: coverage definitions and fleet composition

The first research question compares four transparent percentages rather
than asking readers to follow several similar formulas. Facility participation
is the percentage of retained records reporting positive installed electrical
capacity. The active-facility version uses only records with positive annual
throughput in the denominator. Throughput coverage is the share of recorded
waste processed at facilities reporting positive electricity output. Design-capacity coverage is the share of national waste-processing capacity located at
facilities reporting positive installed electrical capacity.

These measures answer different questions. Facility participation shows how
widely generation equipment appears across records, whereas throughput and
design-capacity coverage show how much waste activity or nominal processing
capacity lies within the generating segment. Positive output is used for the
throughput numerator because installed equipment does not guarantee generation
in every year.

The annual percentages are repeated cross-sections, not direct conversion rates
for continuing facilities. The analysis therefore repeats the FY2005 and FY2024
comparison among administrative lineages observed in both endpoint years, then
applies stricter same-episode and complete-panel checks. Endpoint-only groups
describe changes in observed fleet composition, but administrative appearance
or disappearance is not treated as verified physical opening or closure. An
exact decomposition (Melitz & Polanec, 2015) splits the all-record change into
continuing, appearing, and disappearing records. The
formal definitions and accounting expressions are consolidated in Appendix A.

## 3.5 RQ2: engineering decomposition and component models

### 3.5.1 Quantities and analysis sample

This section proceeds in two steps. First, it models installed generator size
and annual use as separate outcomes. Second, it uses an exact accounting
identity to show how those components combine with waste loading to produce
gross MWh/t. The identity organizes interpretation; it is not a second source
of empirical evidence.

The engineering analysis separates what is installed from how intensively it is
used. Let $G_{it}$ be annual gross generation in megawatt-hours (MWh), $W_{it}$
annual throughput in tonnes, $K_{it}$ installed electrical capacity in
kilowatts (kW), and $C_{it}$ waste-processing design capacity in tonnes per day
(t/day). Define

\[
Y_{it}=\frac{G_{it}}{W_{it}}
\quad\text{(gross generation intensity, MWh/t)},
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

The factor 8.76 converts one kW operating for 8,760 hours into annual MWh. These
quantities come from annual administrative reports rather than continuous meter
or dispatch records. Accordingly, this thesis treats $F_{it}$ as an
administrative annual electrical capacity-factor proxy; later references to
"capacity factor" use this bounded meaning. The definitions imply the exact
facility-year identity

\[
Y_{it}=\frac{8.76}{365}\frac{D_{it}F_{it}}{U_{it}}
=0.024\frac{D_{it}F_{it}}{U_{it}}.
\]

Gross MWh/t is thus a ratio produced jointly by installed sizing, annual use of
that electrical capacity, and annual waste loading. The identity does not say
that any one component is exogenous. For example, throughput, capacity factor,
maintenance, and waste composition may be jointly determined during a year.

The primary sample requires positive installed capacity, throughput, and gross
output. Values are excluded rather than clipped if gross intensity falls
outside 0.01-0.80 MWh/t, electrical capacity factor outside 0.02-1.20,
waste-processing utilization outside 0.02-1.20, or generator design intensity
outside 0.1-100 kW per t/day. A non-missing non-negative reported age and all
model fields are also required. Of 6,660 positive-throughput, positive-output
rows, 149 fail at least one check, leaving 6,511 rows across 493 lineages.
Heating value between 3 and 25 megajoules per kilogram (MJ/kg) is audited as a
plausibility field but is not an inclusion condition for the primary component
models; 102 otherwise valid rows lack it.

Appendix B explains these plausibility bounds and their conservative and broad alternatives.

### 3.5.2 Primary component models

The first pair of models asks whether reported start-year cohorts differ in raw
installed generator size and annual electrical-capacity use after comparing
records with the same observed scale, technology, furnace count, and fiscal
year. Keeping these outcomes separate prevents gross MWh/t from acting as an
ambiguous stand-alone performance score.

Two pooled ordinary-least-squares models are estimated with standard errors clustered by administrative lineage (Wooldridge, 2010). The first models reported installed electrical capacity after adjustment for processing scale, start-year cohort, furnace count, technology groups, and fiscal year. The second models annual electrical capacity factor with the same adjustment set plus waste-processing utilization. The 2010-or-later start-year cohort is the reference group. Reported facility start year is an administrative cohort marker, not a verified generator-installation date. A separate gross-output model relates reported generation to annual throughput and installed capacity under the same cohort, technology, furnace-count, and year adjustments. Appendix A gives the full specifications.

### 3.5.3 Common-control accounting decomposition

This second step is an accounting reconciliation rather than another
performance test. By applying exactly the same rows and controls to every
component, it allocates each adjusted gross-intensity contrast among installed
sizing, annual electrical-capacity use, and waste loading.

Four additional regressions use exactly the same rows and control variables for generator design intensity, capacity factor, waste utilization, and gross generation intensity. Because the four outcomes are algebraically connected, each adjusted gross-intensity cohort gap equals the generator-design component plus the capacity-factor component minus the waste-utilization component. Appendix A reports the formal regression system.

This common-control identity decomposition is an accounting reconciliation of
the relative log-scale components of generator sizing, annual electrical-capacity use, and waste loading. Because the equality is guaranteed by the
definitions and identical regression design matrices, it cannot independently
confirm the outcome models or establish causal mediation. It is distinct from
the primary capacity-factor model above, which
includes $U$ and asks how capacity factor differs at equal observed waste
utilization. Those conditional capacity-factor coefficients cannot be inserted
into the component sum. A sensitivity excludes the 14 lineages whose reported
facility start-year cohort changes during follow-up, leaving 6,291 rows across 479
lineages.

### 3.5.4 Diagnostics and robustness

Appendix B reports checks of whether the component interpretation survives alternative
samples, bounds, time periods, and within-episode comparisons.

# 4. Results

The results follow the analytical frames defined in Table 2. Gross MWh/t
remains a composite gross-output ratio rather than an independent efficiency
measure.

## 4.1 RQ1: facility counts understate waste-volume coverage

Annual repeated-cross-section installed-capacity prevalence rises from 21.6%
of facility records in FY2005 to 41.1% in FY2024. Positive-output facilities handle a much
larger share of waste: throughput coverage rises from 60.5% to 80.1% over the
same period. The design-capacity share at installed-capacity facilities moves
from 56.0% to 70.5%. Figure 1 therefore shows long-run increases with
year-to-year variation under all three denominators, alongside a persistent
count-volume gap.

The lineage diagnostic changes the interpretation of that 19.50-percentage-point rise. Among the 732 administrative lineages observed in both FY2005 and
FY2024, installed-capacity prevalence increases only from 29.92% to 32.10%, or
2.19 points. Among the 678 endpoint-common lineages retaining the same reported
asset episode, it increases from 30.53% to 31.42%, or 0.88 points. The 713
lineages observed in all 20 fiscal years show a similarly modest change, from
29.73% to 32.26%. Table 3 reports every endpoint group.

**Table 3. Endpoint fleet-composition diagnostic**

| Administrative group | FY | Lineages | Installed-capacity lineages | Share |
|:--|--:|--:|--:|--:|
| All endpoint records | 2005 | 1,318 | 285 | 21.62% |
| All endpoint records | 2024 | 1,014 | 417 | 41.12% |
| Endpoint-common lineages | 2005 | 732 | 219 | 29.92% |
| Endpoint-common lineages | 2024 | 732 | 235 | 32.10% |
| Endpoint-common same-episode lineages | 2005 | 678 | 207 | 30.53% |
| Endpoint-common same-episode lineages | 2024 | 678 | 213 | 31.42% |
| FY2005-only lineages | 2005 | 586 | 66 | 11.26% |
| FY2024-only lineages | 2024 | 282 | 182 | 64.54% |

The endpoint-only groups are sharply different: 64.54% of FY2024-only lineages
report installed capacity, compared with 11.26% of FY2005-only lineages. Together
with the much smaller endpoint-common increase, this pattern is consistent with
a substantial contribution from changing observed fleet composition rather than
widespread conversion among continuing lineages. Appearing and disappearing records do not identify physical construction or closure because
administrative appearance and disappearance can also reflect reporting and identity history. An exact decomposition (Melitz & Polanec, 2015) splits the 19.50-point rise into 2.19 points from continuing lineages, 9.02 from appearing records, and 8.29 from disappearing records.

The FY2024 cross-section makes the distinction concrete. The administrative
panel contains 1,014 facility records, of which 417 report positive installed
electrical capacity, giving the 41.1% all-record participation rate. Among the
879 records with positive throughput, 408 report installed capacity, or 46.4%.
Holding the installed-capacity state fixed therefore isolates a 5.3-percentage-point denominator difference. Positive output appears in 410 records: 40.4% of
all records and 46.6% of positive-throughput records. The two output percentages
use the same numerator state and isolate a 6.2-point denominator difference.

The 410 positive-output facilities process 24.70 million of the 30.84 million
recorded tonnes, or 80.1%. In contrast, 469 operating non-generators process
6.14 million tonnes, or 19.9%. Another 126 records report neither positive
throughput nor generation, and nine installed-capacity records report no
positive output. Two FY2024 records report positive output without positive
installed capacity. Installed-capacity and positive-output states are therefore
reported separately rather than forced into one binary partition.

After the predefined output and capacity-factor checks, valid generator rows
cover 79.7% of FY2024 throughput. Their throughput-weighted conditional gross
intensity is 0.425 MWh/t. Multiplying 0.797 by 0.425 gives 0.338 MWh per total
fleet tonne, exactly matching valid gross generation divided by all recorded
throughput. This arithmetic is more informative than the facility count alone:
most recorded waste is already processed at facilities reporting positive
generation, even though installed equipment appears in fewer than half of
facility records.

The result does not imply that the remaining 19.9% of operating throughput can
or should all be equipped, and it does not measure internal electricity use, net
export, heat recovery, or project cost. Matching the facility denominator to
observed activity narrows the count-volume contrast but does not remove it.

## 4.2 RQ2: cohort differences show a substantial installed-sizing component

The engineering-valid generator frame has 6,511 observations from 493 stable
lineages. Median gross intensity is 0.327 MWh/t, median generator design
intensity is 14.0 kW per t/day, median electrical capacity factor is 0.607, and
median waste-processing utilization is 0.609. These summaries describe
generator-years that pass stated bounds, not the full fleet.

Reported facility start-year cohorts differ much more in installed generator
size than in annual capacity factor. Figure 2 summarizes this cohort evidence. Within a fiscal year, start-year cohort and plant age coincide, so these gaps combine design vintage, ageing, and survival. Median design intensity rises from 5.33 kW per t/day
before 1990 to 10.83 in the 1990s, 15.83 in the 2000s, and 20.59 in 2010 or
later. Median gross intensity rises in parallel from 0.145 to 0.283, 0.348, and
0.475 MWh/t. Median electrical capacity factors are 0.619, 0.625, 0.561, and
0.664; they do not show a comparable monotonic gradient.

The raw installed-kW model sharpens this pattern. Relative to the 2010-or-later
cohort and conditional on processing design capacity, technology, furnace count,
and fiscal year, adjusted installed electrical capacity is 79.1% lower before
1990 (95% CI 75.3%-82.3% lower), 58.6% lower for 1990-1999 (53.2%-63.5%), and
23.5% lower for 2000-2009 (16.7%-29.6%). The elasticity of installed kW with
respect to processing t/day is 1.532 (95% CI 1.447-1.617), and the coefficient
of determination ($R^2$) is
0.786. Subtracting one from this elasticity gives the 0.532 design-intensity
elasticity under identical controls; that equality is a change of outcome
scale, not independent replication.

The electrical-capacity-factor model tells a different story. Conditional on
processing scale, waste utilization, technology, furnace count, and fiscal
year, pre-1990 and 1990s capacity factors are 35.3% (95% CI 24.6%-46.8%) and
22.0% (14.4%-30.0%) higher than in the 2010-or-later cohort. The 2000s estimate
is 1.5% higher, with a CI from 4.1% lower to 7.4% higher. Waste
utilization is positively associated with log electrical capacity factor
(coefficient 1.695, 95% CI 1.448 to 1.942), while processing scale is negatively
associated (-0.116, 95% CI -0.162 to -0.070). This model explains 33.9% of log capacity-factor variation. Capacity factor and generator size are mechanically linked: for a given heat input, a smaller generator runs closer to its rating, so the higher equal-utilization capacity factors of older cohorts partly mirror their smaller generators rather than showing better operation.

The common-control decomposition then provides a narrower accounting
reconciliation. Each row of Table 4 uses the same 6,511 observations and the same cohort,
processing-scale, technology, furnace-count, and year controls. The three
component columns are log differences from the 2010-or-later cohort and sum exactly to the directly fitted log gross-intensity difference, a log-additive index decomposition of the kind used in energy analysis (Ang, 2004).

**Table 4. Common-control cohort decomposition of log gross MWh/t**

| Cohort | Generator design $\gamma_D$ | Capacity factor $\gamma_F$ | Waste-loading contribution $-\gamma_U$ | Sum/direct $\gamma_Y$ |
|:--|--:|--:|--:|--:|
| Before 1990 | -1.565 | +0.016 | +0.299 | -1.250 |
| 1990-1999 | -0.883 | +0.020 | +0.172 | -0.690 |
| 2000-2009 | -0.267 | -0.094 | +0.089 | -0.272 |

Installed sizing is the largest absolute point-estimate accounting component in every older
cohort. For
the pre-1990 and 1990s cohorts, common-control capacity-factor differences are
near zero; their positive capacity-factor coefficients of 0.302 and 0.198 in
the primary model arise after conditioning on waste utilization and answer a
different equal-utilization question. For the 2000s cohort, both smaller sizing
and a lower common-control capacity factor contribute. Excluding all 14
cohort-switching lineages leaves 6,291 rows across 479 lineages and produces
the same ordering, with direct log gaps of -1.306, -0.702, and -0.280.

![Figure 2. Reported facility start-year cohort evidence for 6,511 engineering-valid facility-years from 493 administrative lineages. Panels A and B show adjusted percentage differences from the 2010-or-later cohort in installed electrical capacity and annual electrical capacity factor; bars are lineage-clustered 95% confidence intervals. Panel C uses the same sample and common controls to reconcile the direct log gross-MWh/t gap into generator design, capacity-factor, and waste-loading components, each with a lineage-clustered 95% confidence interval. Those components sum by an exact accounting identity and do not estimate causal mediation. Reported facility start year is not a verified generator-installation date.](../../figures/thesis_cohort_components.png)

The direct gross-output model is consistent with the component structure. The
elasticity of annual gross MWh with respect to throughput is 0.638 (95% CI 0.536
to 0.740), and the elasticity with respect to installed electrical capacity is
0.576 (95% CI 0.502 to 0.650), conditional on cohort, observed technology,
furnace count, and year. The model $R^2$ is 0.914. It shows that both waste
loading and installed kW are associated with annual output, but it is not a production
function with exogenous inputs.

Appendix B reports a specification diagnostic, rank persistence, and
robustness checks across periods, weights, bounds, and identity-uncertain
lineages; the component conclusions are stable across them. Generator design
intensity is the most persistent component, with adjacent-year rank persistence
of 0.995 and a within-to-total variance ratio of 0.016, compared with 0.873 and
0.426 for capacity factor. Sizing is therefore mostly a between-asset design
attribute, while annual capacity factor varies much more within assets.

# 5. Discussion

## 5.1 Answers to the research questions

Each analytical margin corrects a different intuitive but incomplete reading of
the fleet. Table 5 separates the tempting interpretation from the
strongest statement supported by the evidence.

**Table 5. Interpretive corrections produced by the two-margin design**

| Common reading | Evidence-based correction | Defensible interpretation |
|:--|:--|:--|
| “Only about 41% generate, so electricity recovery reaches little waste.” | Positive-output facilities handle 80.1% of recorded throughput, while installed-capacity facilities represent 70.5% of design capacity. | Record prevalence is incomplete, but generation is concentrated in larger or more active parts of the observed fleet. |
| “The 19.50-point rise means widespread retrofit of incumbent facilities.” | The rise is 2.19 points among 732 lineages observed at both endpoints. | Changing observed fleet composition is substantial: appearing and disappearing records supply 17.3 of the 19.5 points, but they are not verified openings or closures. |
| “Newer cohorts are simply more efficient.” | Older cohorts have much smaller adjusted installed kW, but not uniformly lower capacity factors; sizing is the largest absolute point-estimate accounting component of each log intensity gap. | Gross MWh/t combines installed sizing, annual capacity use, and waste loading; the component identity is descriptive, not causal. |

**RQ1 is answered by matched state and denominator contrasts, not by one
preferred percentage.** In FY2024, positive-output facilities handle 80.1% of
recorded throughput and installed-capacity facilities hold 70.5% of processing
design capacity, despite installed capacity appearing in only 41.1% of all
records. Generation is therefore concentrated in larger or more heavily used
parts of the observed fleet. The contrast does not mean that 80.1% of waste
becomes electricity or that the covered facilities are environmentally optimal.
It also separates prevalence from incumbent diffusion: the all-record endpoint
increase is 19.50 percentage points, compared with 2.19 points among 732
lineages observed in both endpoint years.

**RQ2 is answered by separating installed design from annual use.** Older
reported start-year cohorts have much smaller adjusted installed electrical
capacity, but not uniformly lower administrative capacity-factor proxies. Gross
MWh/t therefore combines generator sizing, annual capacity use, and waste
loading rather than acting as an independent operating-efficiency score. Under
shared controls, sizing is the largest absolute point-estimate accounting
component of every older-cohort gap.

Together, the answers provide one ordered diagnosis. RQ1 locates electricity
recovery within the fleet, and RQ2 explains the observable structure inside the
generating segment. No result is asked to answer a
question belonging to another frame. That separation is the central thesis
contribution and the main safeguard against an aggregate or conditional result
being interpreted causally.

## 5.2 Relation to prior research

The coverage findings place Japan within a size hierarchy that recent studies
have documented elsewhere. Cui et al. (2026) sort 975 Chinese plants with 2,151
incinerators into three efficiency tiers and find that 38% operate only as
disposal facilities, with mean energy efficiency in super-large incinerators
(over 750 t/day) about 36% above that of small ones (under 300 t/day). This
thesis finds the Japanese counterpart in coverage rather than efficiency: in
FY2024 installed capacity appears in 41.1% of facility records, yet
positive-output facilities handle 80.1% of recorded throughput and
installed-capacity facilities hold 70.5% of design capacity. Sasao (2018)
likewise finds that processing capacity and 24-hour operation raise both heat
and electricity output at Japanese incinerators. The hierarchy therefore
reaches from how efficiently large plants recover energy to whether smaller
plants recover electricity at all. Liu et al. (2025) show for China that
expanding capacity reduced emissions relative to landfill but left plants
carbon-intensive, because efficiency gains have been limited, and that better
sorting and equipment upgrades could halve carbon intensity by 2060. The
endpoint comparison gives a Japanese view of the same distinction between
expansion and effectiveness: the all-record share with installed capacity rose
by 19.50 points between FY2005 and FY2024, but by only 2.19 points among the
732 lineages observed in both years.

Japanese consolidation policy offers the most direct explanation for that
turnover. The 1997 and 2019 notices reviewed in Section 2.2 promoted continuous
plants of 100 t/day or more and recorded a fall from 1,769 incinerators in
FY1998 to 1,120 in FY2016 (Ministry of Health and Welfare Japan, 1997; Ministry
of the Environment Japan, 2019). The 2024 notice reports a further fall to
1,016 by FY2022, with about 60% of plants at 100 t/day or more and an average
capacity of 172 t/day; it recommends 300 t/day or more where feasible and asks
prefectures to plan to FY2050, while noting that some have not renewed their
plans because of coordination and resident difficulties (Ministry of the
Environment Japan, 2024). The endpoint groups match this direction. Only 11.26%
of lineages observed in FY2005 but not FY2024 reported installed capacity,
compared with 64.54% of those observed in FY2024 but not FY2005, which is what
the replacement of small plants by larger ones would produce. The records do
not show which facilities were merged or replaced, so the thesis treats
consolidation as a consistent explanation rather than an estimated effect.

The component findings agree with the closest Japanese evidence on generation
per tonne and extend it to the whole fleet. Shino (2019) examines 22
incinerators in Tokyo's special wards over FY2012-FY2017 and shows that
generation per tonne can be measured precisely while gross thermal efficiency
depends on uncertain calorific values; there, three incinerator replacements
raised overall gross thermal efficiency from 0.145 to 0.155, an increase of
6.9%. This thesis finds the national pattern behind that result. Plants started
before 1990 have about 79% less installed generating capacity than plants
started in 2010 or later at the same processing scale, yet their annual
capacity factors are not lower, and installed sizing is the largest accounting
component of every older cohort's gap in gross MWh/t. Improvement in this fleet
therefore comes mainly through replacement, as the changes in design standards
reviewed in Section 2.2 would predict, rather than through more intensive use
of existing generators. Because start-year cohort and plant age coincide within
any year, the comparison cannot separate design vintage from ageing, but its
direction matches both the Tokyo case and the national design guidance.

The persistence of generator design connects these findings to the lock-in
literature (Seto et al., 2016; Unruh, 2000). Design intensity is the most
stable component in the panel, with adjacent-year rank persistence of 0.995, so
a plant's generator size is effectively set for its working life. The 2024
notice makes the same point prospectively: plants built now may operate until
about 2050, so new plants should allow for future technologies such as carbon
capture, utilisation and storage (Ministry of the Environment Japan, 2024).
Yamada et al. (2023) find that net-zero emissions in the Japanese waste sector
would require switching plastics to biomass-based materials, recycling to raw
materials, and capturing carbon at incinerators, and that extending past plans
is not enough. Taken together, the earlier studies and this thesis point to the
same practical conclusion: in an incineration-heavy system, the decisions that
most shape electricity recovery, and readiness for decarbonisation, are made
when a plant is built or rebuilt.

## 5.3 Implications for academia, practice, and society

**Academic implications.** Existing studies analyze system outcomes, facility
performance, and Japanese waste-to-energy policy, but those questions do not
share one denominator or comparison population. Treating them as if they did can
turn a descriptive fleet share into a performance statement, or a conditional
generator comparison into an explanation of why some facilities lack generators. The thesis shows that the two questions can be studied together without collapsing their estimands, and
that identity reconstruction is part of the research design: endpoint comparisons depend on which annual records are considered continuous.

**Implications for practice.** Monitoring should report facility, throughput,
and design-capacity coverage together. The Ministry's headline count, 41.9% of
incinerators generating electricity, could be published alongside throughput
coverage: in FY2024 the 469 operating non-generators processed 6.14 million
tonnes, 19.9% of recorded waste, which is the volume any further expansion of
generation would address. Prefectural consolidation plans, which target
continuous plants of 300 t/day or more, could be monitored with the same three
measures.
Generator-years should be compared conditional on sizing and start-year cohort
before gross MWh/t is read as an operating gap. These are diagnostic
implications, not a ranked list of projects: whether a municipality should
build, replace, coordinate, maintain, or retire a facility also depends on
capital costs, waste-supply agreements, grid and internal-use conditions, heat
demand, and emissions controls.

**Social implications.** Recovering electricity can reduce wasted combustion
heat, but it does not make waste prevention, reuse, and recycling unnecessary.
Clear measurement prevents a high throughput-coverage statistic from being
presented as proof of environmental optimality, and avoids treating every
non-generating facility as an equally feasible opportunity when local waste
supply, costs, grid access, and alternative treatment arrangements remain
unobserved.

## 5.4 Limitations and next evidence needed

The 20 workbooks are hash-identified and parser mappings are documented, but
their original retrieval timestamps and publisher-side revision history are
unavailable. Future acquisition should archive both.

Stable administrative lineages remain inferred, and the study period overlaps the Heisei municipal mergers, which changed municipality codes and names; matching on municipality may miss or mis-assign some links in merged areas. The resolver addresses exact
duplicates, code breaks, row-order dependence, and known difficult links, but no
physical-site registry verifies ownership, construction, or closure histories.
The blinded clerical-review packet is generated, but an independent reviewer has
not yet completed and adjudicated it. This outstanding validation step is
why the thesis describes deterministic linkage and sensitivity checks rather
than independently audited identity. Administrative absence is therefore not
modeled as a physical outcome.

Generator fields also have strict boundaries. Gross generation is not net
export; on-site use and useful heat are incomplete; reported capacity may differ
from availability; and MWh/t is not the European Union R1 energy-efficiency
indicator, a lifecycle measure, or an economic measure (Grosso et al., 2010).
Heating-value coverage is insufficient for a common thermal measure. Bounds
remove 149 rows but may exclude unusual valid cases or retain plausible-looking
errors.

Reported facility start year is not an equipment date and can bundle original
design, later equipment, reporting, waste, and municipality context. Annual throughput,
capacity factor, maintenance, and output are jointly determined. Controls,
fixed effects, and adjacent differences do not create exogenous variation; the
equations remain accounting identities and conditional descriptions.

The 2010-or-later cohort necessarily enters the panel only from FY2010 onward,
whereas older cohorts span more of the study window. Fiscal-year indicators
create within-year comparisons where cohorts overlap, but they do not remove
selective survival, unrecorded replacement, or cohort-specific reporting. The
adjusted contrasts are conditional administrative differences, not physical
depreciation or technology effects.

The next evidence program has three priorities. First, commissioning,
procurement, or equipment records should verify the administrative lineages
and distinguish physical openings and closures from record changes. Second, net-export, internal-use, useful-heat, outage, cost, and waste-composition records should characterize project
and operating performance. Third, only after policy exposure and credible
comparison units are observed should a later study attempt causal evaluation of
FIT, subsidy, retrofit, or replacement effects.

# 6. Conclusion

Japan's municipal-incineration fleet looks different at two margins. At the
coverage margin, installed capacity appears in 41.1% of FY2024 records, yet
positive-output facilities handle 80.1% of throughput and installed-capacity
facilities hold 70.5% of processing design capacity; the 19.50-point all-record
rise since FY2005 is only 2.19 points among endpoint-common lineages, consistent
with a substantial fleet-composition contribution. At the component margin,
older start-year cohorts have much smaller installed generators but not
uniformly lower annual capacity factors, so sizing is the largest accounting
component of their gross-intensity gaps.

The contribution is a two-margin diagnostic: reconstruct lineages before
comparing facilities over time, separate counts from covered activity, and
separate installed design from annual use. None of these associations is
causal. Future research should verify appearing and disappearing records with
commissioning and closure records, examine first generator installation at
existing facilities once such records are available, add net-export,
useful-heat, cost, and waste-composition data to characterize performance, and,
once policy exposure is observed, evaluate the effects of feed-in tariffs,
subsidies, and facility consolidation.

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
[Trends in the development and operation of municipal waste incineration
facilities]. *Material Cycles and Waste Management Research*, *26*(2), 136-143.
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
Earth & Environment*, *6*, Article 863.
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
waste-energy-carbon development in China. *Nature Energy*, *10*, 215-225.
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
results: FY2024 municipal solid waste treatment survey*. Environmental
Management Bureau, Ministry of the Environment Japan.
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

Yoshida, C., Nakao, A., Yoshida, N., & Yamamoto, S. (2018). Evaluation of
energy recovery technology selection in small-scale waste incineration
facility: Estimation of power generation using heat balance analysis. *Journal
of Japan Society of Civil Engineers, Ser. G (Environmental Research)*, *74*(6),
II_287-II_298. https://doi.org/10.2208/jscejer.74.II_287

# Appendix A. Model coding and focal estimates

## A.1 Coverage and component formulas

This appendix gives the formal definitions behind the coverage and component analyses.

For installed-capacity and positive-output participation:

\[
P_t^{K,all}=\frac{\sum_i I_{it}^{K}}{N_t},\qquad
P_t^{K,active}=\frac{\sum_i I_{it}^{K}I_{it}^{W}}{\sum_i I_{it}^{W}},
\]

\[
P_t^{G,all}=\frac{\sum_i I_{it}^{G}}{N_t},\qquad
P_t^{G,active}=\frac{\sum_i I_{it}^{G}}{\sum_i I_{it}^{W}}.
\]

For throughput and design-capacity coverage:

\[
P_t^{throughput}=\frac{\sum_i W_{it}I_{it}^{G}}{\sum_i W_{it}},\qquad
P_t^{design}=\frac{\sum_i C_{it}I_{it}^{K}}{\sum_i C_{it}}.
\]

The valid-generator fleet identity is

\[
\frac{\sum_i G_{it}^{valid}}{\sum_i W_{it}}
=\left(\frac{\sum_i W_{it}^{valid}}{\sum_i W_{it}}\right)
\left(\frac{\sum_i G_{it}^{valid}}{\sum_i W_{it}^{valid}}\right).
\]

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

With a common design matrix, the component regressions satisfy

\[
\log D_{it}=\mathbf{X}_{it}\boldsymbol\gamma_D+e_{Dit},\quad
\log F_{it}=\mathbf{X}_{it}\boldsymbol\gamma_F+e_{Fit},
\]

\[
\log U_{it}=\mathbf{X}_{it}\boldsymbol\gamma_U+e_{Uit},\quad
\log Y_{it}=\mathbf{X}_{it}\boldsymbol\gamma_Y+e_{Yit},
\]

and therefore \(\gamma_Y=\gamma_D+\gamma_F-\gamma_U\) for each cohort
contrast. This is an accounting identity, not a causal mediation result.

## A.2 Engineering outcome models

The engineering models use 6,511 generator-years from 493 lineages and
lineage-clustered standard errors. Cohort contrasts use 2010 or later as the
reference. The shared controls are log processing capacity, furnace count,
furnace group, facility group, and fiscal-year indicators. The omitted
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

Table A.1 reports every focal coefficient used for the RQ2 interpretation.
Furnace-group, facility-group, furnace-count, fiscal-year, and intercept
coefficients are nuisance adjustments rather than thesis estimands. Section
3.5 defines the models and variables; Table 4 and Appendix Table A.1 report
the estimates needed to evaluate both research questions without consulting
external files.

# Appendix B. Additional methods and diagnostics

## B.1 Lineage reconstruction details

This appendix documents the lineage resolver summarized in Section 3.2. The algorithm is deterministic and proceeds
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
identity-certain sensitivities that exclude all 14 affected lineages rather
than selectively removing individual years.

Known difficult cases are embedded as executable checks. Three pairs that must
link and three pairs that must remain separate are tested directly, including
examples from the FY2019-FY2020 recode and earlier code reuse. The resolver is
also rerun after random row permutation and after insertion of an unrelated
synthetic record in six difficult or duplicate-bearing prefectures. The
lineage/episode mapping must remain unchanged. These golden-link, separation,
permutation, and insertion tests reduce identifiable implementation risks; they
do not make record linkage certain. Any result depending on a
small number of lineages remains vulnerable to unresolved name or configuration
ambiguity. The uncertainty flag makes that vulnerability testable rather than
implicit.

A blinded clerical-review packet provides a further validation gate consistent
with guidance for linked administrative cohorts (Harron et al., 2020). It
contains 35 links around reported first generation, all 16 accepted uncertain links, all 31
gap links, 50 deterministic FY2019-FY2020 bridge links, and a stratified sample
of other accepted pairs. Match scores, algorithmic decisions, and final lineage
IDs are withheld from the reviewer-facing packet. A second reviewer records
same history, different history, indeterminate, or probable reset before the
answer key is opened and disagreements are adjudicated. The packet is generated
and archived; until independent review is completed, it is a protocol and
sensitivity resource rather than evidence of independent validation. This limitation remains explicit throughout the analysis.
Completion and adjudication remain the principal outstanding
linkage-validation step before the reconstructed lineages are described as
independently reviewed.

## B.2 Engineering plausibility bounds

These thresholds are broad plausibility screens, not engineering-performance
standards and not cut points selected to optimize the reported estimates. The
lower bounds remove zeros and near-zero ratios that are inconsistent with the
intended operating-generator-year frame. The 1.20 upper bounds for capacity
factor and waste utilization deliberately allow moderate calendar, reporting,
and denominator mismatch instead of treating 1.00 as an error-free physical
ceiling. Only 5 of 6,511 retained capacity-factor rows exceed 1.00, and the
principal component conclusions remain stable under the conservative-bound
sensitivity. The wide design-intensity range permits heterogeneous generator sizing
while removing ratios likely driven by unit or field errors. Conservative and
broad predefined-bound sensitivities test whether the conclusions depend on
these choices; unusual valid observations may nevertheless be excluded, and
plausible-looking errors may remain.

## B.3 Additional engineering diagnostics

A specification diagnostic compares a baseline regression of $\log Y$ on
reported age, processing scale, waste utilization, heating value, technology,
and year with the same model after adding $\log D$. Both specifications use the
5,806 engineering-valid rows with reported heating value in the 3-25 MJ/kg
plausibility range. This is not a causal mediation design. It asks whether
coefficients previously attributed to age, scale, or utilization are stable
after the omitted installed-sizing component is represented.

Robustness checks split the period into FY2005-FY2014 and FY2015-FY2024, give
each lineage equal total weight, and apply conservative and broad predefined
engineering bounds. Asset-episode fixed effects and exact-adjacent first
differences are used only for operating components that vary meaningfully
within an episode. Design intensity is predominantly a between-asset attribute,
so within-episode change is not presented as its primary estimand.

In the diagnostic's baseline model without generator design intensity, the reported-age
coefficient is -0.0349, the processing-capacity coefficient is 0.1001, and the
waste-utilization coefficient is 0.6699; all have *p*<0.001. After adding log
generator design intensity, the corresponding coefficients become -0.0020
(*p*=0.2977), -0.0092 (*p*=0.1991), and -0.0995 (*p*=0.2038). The sizing coefficient
is 0.7532 (*p*<0.001), and model $R^2$ rises from 0.4737 to 0.8131. This is not a
causal decomposition, and the R-squared increase is partly expected because
design intensity is algebraically related to gross MWh/t. The diagnostic shows
that the former age, scale, and utilization interpretation is sensitive to
whether installed generator sizing is represented; it does not independently
prove that sizing causes the cohort pattern.

Adjacent-year rank persistence is highest for generator design intensity:
0.995 across 5,963 pairs from 470 lineages. Gross-intensity rank persistence is
0.961 and capacity-factor persistence is 0.873. The corresponding within-to-total
variance ratios are 0.016 for log design intensity, 0.089 for log gross
intensity, and 0.426 for log capacity factor. 

The principal component conclusions remain stable across the two ten-year
windows, lineage-equal weighting, and conservative or broad engineering bounds.
For example, the processing-scale coefficient in the design-intensity model is
0.474 in FY2005-FY2014 and 0.577 in FY2015-FY2024; it is 0.520 under conservative
bounds and 0.536 under broad bounds. Excluding every identity-uncertain lineage
leaves 6,450 rows across 487 lineages and gives a nearly unchanged coefficient
of 0.533. Within-asset-episode models also retain a
positive association between utilization and electrical capacity factor. Those
checks strengthen the component description but do not resolve simultaneous
changes in throughput, maintenance, installed capacity, and output.

## B.4 Source workbook provenance

The provenance audit records all 20 workbooks, their filenames, byte sizes,
256-bit Secure Hash Algorithm (SHA-256) hashes, parsed sheet names, detected
header rows, and final field
mappings. The files total 15,158,836 bytes and have 20 distinct hashes. Seventeen
standardized fields are detected in the older workbooks; 19 are detected from
FY2018 onward. Sold-electricity and sales-revenue fields are not detected for
FY2005-FY2017, which is one reason the outcome is gross generation rather than
net export or revenue. Each workbook is identified by its filename, byte size, parsed sheet, detected header row, field mapping, and SHA-256 hash. The original download timestamps were not recorded, so the hashes identify the files used in this study but do not reconstruct the publisher's full file history.

