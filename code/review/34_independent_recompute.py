#!/usr/bin/env python3
"""Recompute the thesis numbers without using the analysis pipeline.

This is a review tool, not canonical evidence. It reads the identified panel
and two raw workbooks, rebuilds every ratio, sample and model from the raw
columns with its own code (numpy least squares and a hand-written
cluster-robust covariance), and compares each result with the value printed in
the thesis. It imports nothing from ``code/analysis``.

Run from the repository root:

    .venv/bin/python code/review/34_independent_recompute.py

The exit code is 1 if any value differs from the thesis.
"""

from __future__ import annotations

import re
import sys
import unicodedata
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[2]
PANEL = ROOT / "data" / "processed" / "incineration_panel_identified.csv"
RAW = ROOT / "data" / "raw" / "facility_annual"
COHORTS = ["Before 1990", "1990-1999", "2000-2009"]
RESULTS: list[bool] = []
VERBOSE = "--verbose" in sys.argv


def chk(label: str, got: float, want: float, tol: float = 0.0) -> None:
    ok = abs(float(got) - want) <= tol
    RESULTS.append(ok)
    if VERBOSE or not ok:
        print(f"{'ok ' if ok else 'XX '} {label:58s} got {float(got):>12.4f}  thesis {want}")


def section(title: str) -> int:
    print(f"\n{title}")
    return len(RESULTS)


def close(start: int) -> None:
    print(f"   {sum(RESULTS[start:])} of {len(RESULTS) - start} match")


d = pd.read_csv(PANEL, low_memory=False)
num = lambda col: pd.to_numeric(d[col], errors="coerce")  # noqa: E731
W, C, K, G = num("throughput_t_year"), num("capacity_t_day"), num("power_capacity_kw"), num("power_generated_mwh")
d["W"], d["C"], d["K"], d["G"] = W.fillna(0), C, K, G
d["gen"], d["out"], d["thr"] = K.fillna(0) > 0, G.fillna(0) > 0, W.fillna(0) > 0

# --------------------------------------------------------------------------
start = section("1. Panel and linkage counts (Section 3.3)")
chk("records", len(d), 23593)
chk("lineages", d.stable_site_id.nunique(), 1690)
chk("asset episodes", d.asset_episode_id.nunique(), 1767)
chk("one record per lineage and year (duplicates)", d.duplicated(["stable_site_id", "fiscal_year"]).sum(), 0)
in_year = lambda col, fy: set(d.loc[(d.fiscal_year == fy) & d[col].notna(), col].astype(str).str.strip())  # noqa: E731
chk("lineages present in FY2009 and FY2013", len(in_year("stable_site_id", 2009) & in_year("stable_site_id", 2013)), 1135)
chk("official codes present in FY2009 and FY2013", len(in_year("facility_code", 2009) & in_year("facility_code", 2013)), 882)
linked = len(in_year("stable_site_id", 2019) & in_year("stable_site_id", 2020))
chk("lineages linking FY2019 to FY2020", linked, 1064)
chk("share of FY2019 records (%)", 100 * linked / (d.fiscal_year == 2019).sum(), 97.3, 0.05)
uncertain = d[d.identity_match_uncertain.astype(str).str.lower().isin(["true", "1"])]
chk("narrow-margin links", len(uncertain), 16)
chk("lineages with a narrow-margin link", uncertain.stable_site_id.nunique(), 14)
close(start)

# --------------------------------------------------------------------------
start = section("2. Coverage and the FY2024 groups (Section 4.1, Table 3)")
y5, y24 = d[d.fiscal_year == 2005], d[d.fiscal_year == 2024]
for fy, year, (facility, throughput, capacity) in ((2005, y5, (21.6, 60.5, 56.0)), (2024, y24, (41.1, 80.1, 70.5))):
    chk(f"FY{fy} facility coverage (%)", 100 * year.gen.mean(), facility, 0.05)
    chk(f"FY{fy} throughput coverage (%)", 100 * year.W[year.out].sum() / year.W.sum(), throughput, 0.05)
    chk(f"FY{fy} capacity coverage (%)", 100 * year.C[year.gen].sum() / year.C.sum(), capacity, 0.05)
for label, got, want in (
    ("FY2005 records", len(y5), 1318), ("FY2005 with generator", y5.gen.sum(), 285),
    ("FY2024 records", len(y24), 1014), ("FY2024 with generator", y24.gen.sum(), 417),
    ("FY2024 throughput and output", (y24.thr & y24.out).sum(), 410),
    ("FY2024 throughput, no output", (y24.thr & ~y24.out).sum(), 469),
    ("FY2024 generator, no throughput", (y24.gen & ~y24.thr).sum(), 9),
    ("FY2024 no generator, no throughput", (~y24.gen & ~y24.thr).sum(), 126),
    ("FY2024 output without generator", (y24.out & ~y24.gen).sum(), 2),
    ("FY2024 with throughput", y24.thr.sum(), 879),
    ("FY2024 throughput and generator", (y24.thr & y24.gen).sum(), 408),
):
    chk(label, got, want)
chk("FY2024 throughput with output (million t)", y24.W[y24.thr & y24.out].sum() / 1e6, 24.70, 0.005)
chk("FY2024 throughput without output (million t)", y24.W[y24.thr & ~y24.out].sum() / 1e6, 6.14, 0.005)
chk("FY2024 mean waste, facilities that generate (t)", y24.W[y24.thr & y24.out].mean(), 60000, 500)
chk("FY2024 mean waste, facilities that do not (t)", y24.W[y24.thr & ~y24.out].mean(), 13000, 500)
chk("FY2024 total throughput (million t)", y24.W.sum() / 1e6, 30.84, 0.005)
chk("generator among records with throughput (%)", 100 * y24.gen[y24.thr].mean(), 46.4, 0.05)
chk("output among records with throughput (%)", 100 * y24.out[y24.thr].mean(), 46.6, 0.05)
close(start)

# --------------------------------------------------------------------------
start = section("3. Endpoint groups and the coverage split (Section 4.2, Table 4)")
a, b = y5.set_index("stable_site_id"), y24.set_index("stable_site_id")
S, X, E = a.index.intersection(b.index), a.index.difference(b.index), b.index.difference(a.index)
same = S[(a.asset_episode_id[S] == b.asset_episode_id[S]).values]
years = d.groupby("stable_site_id").fiscal_year.nunique()
all20 = years.index[years == 20]
for label, got, want in (
    ("lineages in both years", len(S), 732), ("with generator FY2005", a.gen[S].sum(), 219), ("with generator FY2024", b.gen[S].sum(), 235),
    ("same asset episode", len(same), 678), ("same episode, generator FY2005", a.gen[same].sum(), 207), ("same episode, generator FY2024", b.gen[same].sum(), 213),
    ("changed asset episode", len(S.difference(same)), 54),
    ("net generators added where the episode changed", b.gen[S.difference(same)].sum() - a.gen[S.difference(same)].sum(), 10),
    ("lineages in all 20 years", len(all20), 713), ("all 20 years, generator FY2005", a.gen[all20].sum(), 212), ("all 20 years, generator FY2024", b.gen[all20].sum(), 230),
    ("FY2005 only", len(X), 586), ("FY2005 only with generator", a.gen[X].sum(), 66),
    ("FY2024 only", len(E), 282), ("FY2024 only with generator", b.gen[E].sum(), 182),
):
    chk(label, got, want)
known = lambda s: s[s > 0]  # noqa: E731  (sizes use records that report a processing capacity)
for label, got, want in (
    ("median t/day, all FY2005", known(y5.C).median(), 80), ("median t/day, all FY2024", known(y24.C).median(), 120),
    ("median t/day, both years FY2005", known(a.C[S]).median(), 100), ("median t/day, both years FY2024", known(b.C[S]).median(), 120),
    ("median t/day, FY2005 only", known(a.C[X]).median(), 50.5), ("median t/day, FY2024 only", known(b.C[E]).median(), 128),
):
    chk(label, got, want, 0.01)
for label, got, want in (
    ("FY2024 only: 100 t/day or more (%)", 100 * (known(b.C[E]) >= 100).mean(), 61.9),
    ("FY2005 only: 100 t/day or more (%)", 100 * (known(a.C[X]) >= 100).mean(), 35.3),
    ("all FY2005: 100 t/day or more (%)", 100 * (known(y5.C) >= 100).mean(), 44.5), ("all FY2024: 100 t/day or more (%)", 100 * (known(y24.C) >= 100).mean(), 56.9),
    ("all FY2005: 300 t/day or more (%)", 100 * (known(y5.C) >= 300).mean(), 15.3), ("all FY2024: 300 t/day or more (%)", 100 * (known(y24.C) >= 300).mean(), 18.3),
):
    chk(label, got, want, 0.05)
within = b.gen[S].mean() - a.gen[S].mean()
entry = len(E) / len(y24) * (b.gen[E].mean() - b.gen[S].mean())
leave = len(X) / len(y5) * (a.gen[S].mean() - a.gen[X].mean())
total = y24.gen.mean() - y5.gen.mean()
chk("split: continuing lineages (points)", 100 * within, 2.19, 0.005)
chk("split: appearing records (points)", 100 * entry, 9.02, 0.005)
chk("split: disappearing records (points)", 100 * leave, 8.29, 0.005)
chk("split: total change (points)", 100 * total, 19.50, 0.005)
chk("split: parts minus total", 100 * (within + entry + leave - total), 0, 1e-9)
ordered = d.sort_values(["stable_site_id", "fiscal_year"])
first = ordered.groupby("stable_site_id").gen.first()
chk("lineages first seen without a generator, later with one", (~first & ordered.groupby("stable_site_id").gen.any()).sum(), 55)
close(start)
no_capacity = int((~(y24.C > 0)).sum())
print(f"   note: {no_capacity} FY2024 records report no processing capacity; over all {len(y24)} records the shares are "
      f"{100 * (y24.C >= 100).mean():.1f}% and {100 * (y24.C >= 300).mean():.1f}%, and the FY2024-only median is {b.C[E].median():g} t/day")

# --------------------------------------------------------------------------
start = section("4. RQ2 sample, identity and medians (Section 3.5.1, Tables 6 and A.4)")
base = d[(K > 0) & (W > 0) & (G > 0)].copy()
base["D"], base["F"], base["U"], base["Y"] = base.K / base.C, base.G / (8.76 * base.K), base.W / (365 * base.C), base.G / base.W
age = base.fiscal_year - base.year_started
bounds = base.Y.between(0.01, 0.80) & base.F.between(0.02, 1.20) & base.U.between(0.02, 1.20) & base.D.between(0.1, 100)
s = base[bounds & age.notna() & (age >= 0)].copy()
chk("records with generator, throughput and output", len(base), 6660)
chk("records failing a check", len(base) - len(s), 149)
chk("records in the sample", len(s), 6511)
chk("lineages in the sample", s.stable_site_id.nunique(), 493)
chk("identity Y = 0.024 D F / U (largest error)", (s.Y - 0.024 * s.D * s.F / s.U).abs().max(), 0, 1e-9)
chk("worked example 0.024 x 14 x 0.6 / 0.5", 0.024 * 14 * 0.6 / 0.5, 0.403, 0.0005)
chk("pipeline utilization equals W / (365 C) (largest error)", (d.capacity_utilization - W / (365 * C)).abs().max(), 0, 1e-9)
chk("capacity factor above 1", (s.F > 1).sum(), 5)
s["cohort"] = pd.cut(s.year_started, [-np.inf, 1989, 1999, 2009, np.inf], labels=[*COHORTS, "2010 or later"]).astype(str)
table5 = {"Before 1990": (869, 5.33, 0.619, 0.536, 0.145), "1990-1999": (2051, 10.83, 0.625, 0.576, 0.283),
          "2000-2009": (2443, 15.83, 0.561, 0.619, 0.348), "2010 or later": (1148, 20.59, 0.664, 0.684, 0.475)}
for cohort, (n, size, factor, util, gross) in table5.items():
    g = s[s.cohort == cohort]
    chk(f"{cohort}: records", len(g), n)
    chk(f"{cohort}: median generator size", g.D.median(), size, 0.005)
    chk(f"{cohort}: median capacity factor", g.F.median(), factor, 0.0005)
    chk(f"{cohort}: median utilization", g.U.median(), util, 0.0005)
    chk(f"{cohort}: median gross MWh/t", g.Y.median(), gross, 0.0005)
for label, got, want, tol in (("all: median generator size", s.D.median(), 14.0, 0.05), ("all: median capacity factor", s.F.median(), 0.607, 0.0005),
                              ("all: median utilization", s.U.median(), 0.609, 0.0005), ("all: median gross MWh/t", s.Y.median(), 0.327, 0.0005)):
    chk(label, got, want, tol)
table_a4 = {"Before 1990": (66, 55, 41, 28, 22), "1990-1999": (104, 102, 104, 103, 99), "2000-2009": (90, 126, 126, 127, 124), "2010 or later": (0, 7, 49, 110, 156)}
for cohort, counts in table_a4.items():
    for fy, want in zip((2005, 2010, 2015, 2020, 2024), counts):
        chk(f"{cohort}: records in FY{fy}", ((s.cohort == cohort) & (s.fiscal_year == fy)).sum(), want)
heating = pd.to_numeric(s.heating_value_kj_kg, errors="coerce") / 1000
chk("heating value missing", heating.isna().sum(), 102)
chk("heating value outside 3-25 MJ/kg", (heating.notna() & ~heating.between(3, 25)).sum(), 603)
chk("heating value below 3 MJ/kg", (heating < 3).sum(), 581)
chk("heating value above 25 MJ/kg", (heating > 25).sum(), 22)
chk("heating value within range", heating.between(3, 25).sum(), 5806)
close(start)

# --------------------------------------------------------------------------
start = section("5. Models and decomposition (Section 4.3, Tables 7, 8 and A.1)")
norm = lambda v: "" if pd.isna(v) else re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(v)))  # noqa: E731
furnace, facility = s.furnace_type.map(norm), s.facility_type.map(norm)
s["furnace_group"] = np.select([furnace.str.contains("ストーカ"), furnace.str.contains("流動床"), furnace.str.contains("シャフト"), furnace.str.contains("回転")],
                               ["Stoker", "Fluidized bed", "Shaft", "Rotary"], "Other/unknown")
s["facility_group"] = np.select([facility.str.contains("ガス化"), facility.str.contains("焼却")], ["Gasification/melting", "Incineration"], "Other/unknown")
s["logC"], s["logW"], s["logK"], s["logG"] = np.log(s.C), np.log(s.W), np.log(s.K), np.log(s.G)


def design(frame: pd.DataFrame, extra: tuple[str, ...] = (), drop: tuple[str, ...] = ()) -> pd.DataFrame:
    dummies = lambda col, ref, prefix: pd.get_dummies(frame[col], dtype=float).drop(columns=[ref]).add_prefix(prefix)  # noqa: E731
    X = pd.concat([pd.Series(1.0, frame.index, name="const"), frame[[*extra, "logC"]], pd.to_numeric(frame.n_furnaces, errors="coerce").rename("furnaces"),
                   dummies("cohort", "2010 or later", ""), dummies("furnace_group", "Fluidized bed", "furnace_"),
                   dummies("facility_group", "Gasification/melting", "facility_"), dummies("fiscal_year", frame.fiscal_year.min(), "fy")], axis=1).astype(float)
    X = X.drop(columns=list(drop))
    return X.loc[:, X.abs().sum() > 0]


def ols(y: pd.Series, X: pd.DataFrame, groups: pd.Series, weights: pd.Series | None = None):
    w = np.sqrt(np.ones(len(y)) if weights is None else weights.values)
    Xv, yv = X.values * w[:, None], y.values * w
    inverse = np.linalg.inv(Xv.T @ Xv)
    beta = inverse @ Xv.T @ yv
    resid = yv - Xv @ beta
    meat = np.zeros((Xv.shape[1], Xv.shape[1]))
    for _, rows in pd.Series(np.arange(len(yv))).groupby(groups.values):
        score = Xv[rows.values].T @ resid[rows.values]
        meat += np.outer(score, score)
    n, k, g = len(yv), Xv.shape[1], groups.nunique()
    cov = inverse @ meat @ inverse * (g / (g - 1)) * ((n - 1) / (n - k))
    r2 = 1 - (resid @ resid) / ((yv - yv.mean()) @ (yv - yv.mean()))
    return pd.Series(beta, X.columns), pd.Series(np.sqrt(np.diag(cov)), X.columns), r2


pct = lambda value: 100 * (np.exp(value) - 1)  # noqa: E731
Xb, lineage = design(s), s.stable_site_id
bK, seK, r2K = ols(s.logK, Xb, lineage)
for term, estimate, se in (("Before 1990", -1.565, 0.084), ("1990-1999", -0.883, 0.063), ("2000-2009", -0.267, 0.043), ("logC", 1.532, 0.044)):
    chk(f"installed capacity: {term}", bK[term], estimate, 0.0006)
    chk(f"installed capacity SE: {term}", seK[term], se, 0.0006)
chk("installed capacity R2", r2K, 0.786, 0.0006)
chk("elasticity interval, low", bK["logC"] - 1.96 * seK["logC"], 1.447, 0.0011)
chk("elasticity interval, high", bK["logC"] + 1.96 * seK["logC"], 1.617, 0.0011)
for cohort, lower, small, large in (("Before 1990", 79.1, 75.3, 82.3), ("1990-1999", 58.6, 53.2, 63.5), ("2000-2009", 23.5, 16.7, 29.6)):
    chk(f"installed capacity lower (%): {cohort}", -pct(bK[cohort]), lower, 0.05)
    chk("  interval, smaller end", -pct(bK[cohort] + 1.96 * seK[cohort]), small, 0.06)
    chk("  interval, larger end", -pct(bK[cohort] - 1.96 * seK[cohort]), large, 0.06)
bF, seF, r2F = ols(np.log(s.F), design(s, extra=("U",)), lineage)
for term, estimate, se in (("Before 1990", 0.302, 0.042), ("1990-1999", 0.198, 0.032), ("2000-2009", 0.015, 0.029), ("logC", -0.116, 0.024), ("U", 1.695, 0.126)):
    chk(f"capacity factor at equal utilization: {term}", bF[term], estimate, 0.0006)
    chk(f"capacity factor at equal utilization SE: {term}", seF[term], se, 0.0006)
chk("capacity factor at equal utilization R2", r2F, 0.339, 0.0006)
chk("utilization coefficient interval, low", bF["U"] - 1.96 * seF["U"], 1.448, 0.0011)
chk("utilization coefficient interval, high", bF["U"] + 1.96 * seF["U"], 1.942, 0.0011)
for cohort, point, low, high in (("Before 1990", 35.3, 24.6, 46.8), ("1990-1999", 22.0, 14.4, 30.0), ("2000-2009", 1.5, -4.1, 7.4)):
    chk(f"Appendix A.2, equal utilization (%): {cohort}", pct(bF[cohort]), point, 0.05)
    chk("  interval, low", pct(bF[cohort] - 1.96 * seF[cohort]), low, 0.06)
    chk("  interval, high", pct(bF[cohort] + 1.96 * seF[cohort]), high, 0.06)
part = {name: ols(np.log(s[name]), Xb, lineage) for name in "DFUY"}
table7 = {"Before 1990": (-1.565, 0.016, 0.299, -1.250, 71.3, 125), "1990-1999": (-0.883, 0.020, 0.172, -0.690, 49.8, 128), "2000-2009": (-0.267, -0.094, 0.089, -0.272, 23.8, 98)}
table6 = {"Before 1990": (1.6, -6.9, 10.8), "1990-1999": (2.1, -5.0, 9.6), "2000-2009": (-9.0, -14.3, -3.3)}
for cohort, (size, factor, util, gap, lower, share) in table7.items():
    gd, gf, gu, gy = (part[name][0][cohort] for name in "DFUY")
    chk(f"Table 8 {cohort}: generator size", gd, size, 0.0006)
    chk(f"Table 8 {cohort}: capacity factor", gf, factor, 0.0006)
    chk(f"Table 8 {cohort}: utilization (sign reversed)", -gu, util, 0.0006)
    chk(f"Table 8 {cohort}: total gap", gy, gap, 0.0006)
    chk(f"Table 8 {cohort}: total gap, lower (%)", -pct(gy), lower, 0.05)
    chk(f"Table 8 {cohort}: parts minus total", gd + gf - gu - gy, 0, 1e-9)
    chk(f"Table 8 {cohort}: generator-size share (%)", 100 * gd / gy, share, 0.5)
    point, low, high = table6[cohort]
    se = part["F"][1][cohort]
    chk(f"Table 7, all records (%): {cohort}", pct(gf), point, 0.05)
    chk("  interval, low", pct(gf - 1.96 * se), low, 0.06)
    chk("  interval, high", pct(gf + 1.96 * se), high, 0.06)
opening_year = s.fiscal_year == s.year_started
settled = s[~opening_year]
bL, seL, _ = ols(np.log(settled.F), design(settled), settled.stable_site_id)
chk("Table 7, records without start-year records", len(settled), 6330)
for cohort, point, low, high in (("Before 1990", -7.8, -15.5, 0.5), ("1990-1999", -7.0, -13.3, -0.2), ("2000-2009", -16.1, -20.9, -11.0)):
    chk(f"Table 7, without start-year records (%): {cohort}", pct(bL[cohort]), point, 0.05)
    chk("  interval, low", pct(bL[cohort] - 1.96 * seL[cohort]), low, 0.06)
    chk("  interval, high", pct(bL[cohort] + 1.96 * seL[cohort]), high, 0.06)
    chk("  smaller than the generator-size difference", float(abs(bL[cohort]) < abs(bK[cohort])), 1)
    chk("  capacity-factor part without start-year records", bL[cohort], {"Before 1990": -0.08, "1990-1999": -0.07, "2000-2009": -0.18}[cohort], 0.005)
last_year = d[d.thr].groupby("stable_site_id").fiscal_year.max()
closing_year = (s.fiscal_year == s.stable_site_id.map(last_year)) & (s.fiscal_year < 2024)
steady = s[~opening_year & ~closing_year]
bM, _, _ = ols(np.log(steady.F), design(steady), steady.stable_site_id)
chk("records from a facility's last operating year", closing_year.sum(), 86)
for cohort, lower in (("Before 1990", 5.6), ("1990-1999", 6.4), ("2000-2009", 15.9)):
    chk(f"without start-year and last-year records, lower (%): {cohort}", -pct(bM[cohort]), lower, 0.05)
newest = s.cohort == "2010 or later"
chk("start-year records in the sample", opening_year.sum(), 181)
chk("  of which in the newest cohort", (opening_year & newest).sum(), 148)
chk("  newest cohort, FY2005-FY2014 records", (newest & (s.fiscal_year <= 2014)).sum(), 102)
chk("  newest cohort, FY2005-FY2014 start-year records", (newest & opening_year & (s.fiscal_year <= 2014)).sum(), 34)
chk("  newest cohort, median capacity factor in the start year", s.F[newest & opening_year].median(), 0.452, 0.0005)
chk("  newest cohort, median capacity factor a year later", s.F[newest & (s.fiscal_year - s.year_started == 1)].median(), 0.685, 0.0005)
chk("records reporting full continuous operation", s.operation_mode.map(norm).str.contains("全連続運転").sum(), 6500)
chk("median generator size, all cohorts", s.D.median(), 14.00, 0.005)
start05, end24 = (s[s.fiscal_year == fy].set_index("stable_site_id") for fy in (2005, 2024))
shared = start05.index.intersection(end24.index)
shared = shared[(end24.year_started[shared] - start05.year_started[shared]).abs() < 5]
growth = end24.D[shared] / start05.D[shared] - 1
chk("lineages in the sample in both years with a similar start year", len(shared), 173)
chk("  median change in generator size", growth.median(), 0, 0.0005)
chk("  changed by more than 5%", (growth.abs() > 0.05).sum(), 47)
chk("  of which rose", (growth > 0.05).sum(), 34)
close(start)

# --------------------------------------------------------------------------
start = section("6. Robustness, thermal check, persistence and fleet figure (Appendices A.3, B.3)")


def gaps(frame: pd.DataFrame, weights: pd.Series | None = None) -> list[tuple[float, float]]:
    X = design(frame)
    total, size = (ols(np.log(frame[name]), X, frame.stable_site_id, weights)[0] for name in "YD")
    return [(round(total[c], 2), round(size[c], 2)) for c in COHORTS]


def chk_row(label: str, frame: pd.DataFrame, want: list[tuple[float, float]], records: int, lineages: int, weights: pd.Series | None = None) -> None:
    ok = gaps(frame, weights) == want and len(frame) == records and frame.stable_site_id.nunique() == lineages
    RESULTS.append(ok)
    if VERBOSE or not ok:
        print(f"{'ok ' if ok else 'XX '} Table A.2: {label}: got {gaps(frame, weights)}, {len(frame)} records, {frame.stable_site_id.nunique()} lineages")


chk_row("primary sample", s, [(-1.25, -1.56), (-0.69, -0.88), (-0.27, -0.27)], 6511, 493)
chk_row("FY2005-FY2014 only", s[s.fiscal_year <= 2014], [(-1.07, -1.35), (-0.51, -0.69), (-0.14, -0.11)], 2882, 356)
chk_row("FY2015-FY2024 only", s[s.fiscal_year >= 2015], [(-1.31, -1.64), (-0.74, -0.93), (-0.29, -0.29)], 3629, 444)
chk_row("each lineage weighted equally", s, [(-1.41, -1.74), (-0.80, -0.97), (-0.33, -0.33)], 6511, 493, 1 / s.groupby("stable_site_id").stable_site_id.transform("size"))
chk_row("without narrow-margin lineages", s[~s.stable_site_id.isin(set(uncertain.stable_site_id))], [(-1.25, -1.57), (-0.69, -0.88), (-0.27, -0.27)], 6450, 487)
chk_row("still in the sample in FY2024", s[s.stable_site_id.isin(set(s.loc[s.fiscal_year == 2024, "stable_site_id"]))], [(-1.21, -1.49), (-0.70, -0.91), (-0.27, -0.27)], 5642, 401)
chk_row("without start-year records", settled, [(-1.27, -1.56), (-0.71, -0.88), (-0.29, -0.26)], 6330, 476)
slope = lambda frame: ols(np.log(frame.D), design(frame), frame.stable_site_id)[0]["logC"]  # noqa: E731
for label, frame, want in (("primary sample", s, 0.532), ("FY2005-FY2014", s[s.fiscal_year <= 2014], 0.474), ("FY2015-FY2024", s[s.fiscal_year >= 2015], 0.577),
                           ("without narrow-margin lineages", s[~s.stable_site_id.isin(set(uncertain.stable_site_id))], 0.533)):
    chk(f"generator size on log processing capacity: {label}", slope(frame), want, 0.0006)
chk("narrow-margin lineages in the sample", len(set(uncertain.stable_site_id) & set(s.stable_site_id)), 6)
h = s[heating.between(3, 25)].assign(H=heating)
Xh = design(h)
heat, ratio, gross = (ols(np.log(values), Xh, h.stable_site_id)[0] for values in (h.H, h.Y * 3.6 / h.H, h.Y))
for cohort, want in (("Before 1990", -0.050), ("1990-1999", 0.003), ("2000-2009", -0.015)):
    chk(f"heating-value part: {cohort}", heat[cohort], want, 0.0006)
    chk(f"thermal parts minus gap: {cohort}", heat[cohort] + ratio[cohort] - gross[cohort], 0, 1e-9)


def persistence(col: str) -> float:
    rank = s.assign(rank=s.groupby("fiscal_year")[col].rank(pct=True))[["stable_site_id", "fiscal_year", "rank"]]
    following = rank.assign(fiscal_year=rank.fiscal_year - 1).rename(columns={"rank": "next_rank"})
    merged = rank.merge(following, on=["stable_site_id", "fiscal_year"])
    return merged["rank"].corr(merged["next_rank"])


chk("year-to-year rank persistence: generator size", persistence("D"), 0.995, 0.0015)
chk("year-to-year rank persistence: capacity factor", persistence("F"), 0.873, 0.0015)
chk("year-to-year rank persistence: gross MWh/t", persistence("Y"), 0.961, 0.0015)
# The fleet figure uses the pipeline's own rule: generator, throughput and
# output above zero, gross MWh/t and capacity factor within bounds.
fleet = base[(base.fiscal_year == 2024) & base.Y.between(0.01, 0.80) & base.F.between(0.02, 1.20)]
chk("FY2024 throughput at records within bounds (%)", 100 * fleet.W.sum() / y24.W.sum(), 79.7, 0.05)
chk("FY2024 gross MWh/t at those records", fleet.G.sum() / fleet.W.sum(), 0.425, 0.0005)
chk("FY2024 gross MWh/t across the fleet", fleet.G.sum() / y24.W.sum(), 0.338, 0.0005)
close(start)
rq2_2024 = s[s.fiscal_year == 2024]
print(f"   note: the fleet figure uses {len(fleet)} FY2024 records; the RQ2 sample keeps {len(rq2_2024)} of them "
      f"({100 * rq2_2024.W.sum() / y24.W.sum():.1f}% of throughput), because it also requires a start year not after the fiscal year")

# --------------------------------------------------------------------------
start = section("7. Start years, generation by size, and the national split (Sections 4.2 and 4.4, Tables 5 and 9)")
newer = lambda rows: rows.year_started >= 2005  # noqa: E731
chk("appearing lineages with a start year of 2005 or later", newer(b.loc[E]).sum(), 234)
chk("  share (%)", 100 * newer(b.loc[E]).mean(), 83.0, 0.05)
chk("  of which with a generator", (newer(b.loc[E]) & b.gen[E]).sum(), 167)
chk("lineages in both years with a start year of 2005 or later", newer(b.loc[S]).sum(), 66)
chk("  share (%)", 100 * newer(b.loc[S]).mean(), 9.0, 0.05)
final_year = d.groupby("stable_site_id").fiscal_year.transform("max")
final = d[(d.fiscal_year == final_year) & d.stable_site_id.isin(set(X))]
chk("disappearing lineages with no throughput in the last record", (~final.thr).sum(), 359)
chk("  share (%)", 100 * (~final.thr).mean(), 61.3, 0.05)
chk("earlier records of lineages in both years with no throughput (%)", 100 * (~d.thr[(d.fiscal_year < 2024) & d.stable_site_id.isin(S)]).mean(), 8.9, 0.05)
STARTS = {"Before 1990": (0, 1989), "1990-1999": (1990, 1999), "2000-2009": (2000, 2009), "2010 or later": (2010, 9999)}
table5_new = {(False, "Before 1990"): (47, 1, 2.1, 0.43, 1.4), (False, "1990-1999"): (145, 2, 1.4, 0.94, 3.1), (False, "2000-2009"): (62, 7, 11.3, 0.50, 1.6), (False, "2010 or later"): (91, 26, 28.6, 0.44, 1.4),
              (True, "Before 1990"): (82, 22, 26.8, 1.50, 4.9), (True, "1990-1999"): (185, 100, 54.1, 2.03, 6.6), (True, "2000-2009"): (132, 118, 89.4, 0.28, 0.9), (True, "2010 or later"): (135, 134, 99.3, 0.02, 0.1)}
for (large, name), (records, generating, share, waste, national) in table5_new.items():
    cell = y24[y24.thr & ((y24.C >= 100) == large) & y24.year_started.between(*STARTS[name])]
    label = f"Table 5, {'100 t/day or more' if large else 'under 100 t/day'}, {name}"
    chk(f"{label}: records", len(cell), records)
    chk(f"{label}: generating", cell.out.sum(), generating)
    chk(f"{label}: share (%)", 100 * cell.out.mean(), share, 0.05)
    chk(f"{label}: waste without generation (Mt)", cell.W[~cell.out].sum() / 1e6, waste, 0.005)
    chk(f"{label}: share of all waste (%)", 100 * cell.W[~cell.out].sum() / y24.W.sum(), national, 0.05)
for name, share in (("Before 1990", 29.2), ("1990-1999", 47.5), ("2000-2009", 83.3)):
    chk(f"FY2005, 100 t/day or more, {name}: share generating (%)", 100 * y5.out[y5.thr & (y5.C >= 100) & y5.year_started.between(*STARTS[name])].mean(), share, 0.05)
idle = y24[y24.thr & ~y24.out]
older = idle[(idle.C >= 100) & (idle.year_started < 2000)]
chk("non-generating, 100 t/day or more, started before 2000", len(older), 145)
chk("  waste (million t)", older.W.sum() / 1e6, 3.53, 0.005)
chk("  share of waste without generation (%)", 100 * older.W.sum() / idle.W.sum(), 57.5, 0.05)
chk("  share of all waste (%)", 100 * older.W.sum() / y24.W.sum(), 11.4, 0.05)
chk("  youngest is at least 25 years old in FY2024", (2024 - older.year_started).min(), 25)
chk("  of which below 200 t/day", (older.C < 200).sum(), 111)
recent = y24[y24.thr & (y24.year_started >= 2010) & (y24.C < 100)]
for label, rows, want in (("70-99 t/day", recent[recent.C >= 70], (24, 27)), ("below 70 t/day", recent[recent.C < 70], (2, 64))):
    chk(f"started in 2010 or later, {label}: generating", rows.out.sum(), want[0])
    chk(f"started in 2010 or later, {label}: records", len(rows), want[1])
was, now = a.loc[S], b.loc[S]
still = (was.C >= 100) & was.thr & ~was.out & now.thr
chk("continuing, 100 t/day or more, no generation in FY2005, still operating", still.sum(), 152)
chk("  generating in FY2024", (still & now.out).sum(), 22)
rebuilt = now.year_started - was.year_started >= 5
chk("  of which with a start year at least five years later", (still & now.out & rebuilt).sum(), 9)
chk("  without such a later start year", (still & ~rebuilt).sum(), 140)
chk("  without such a later start year, generating in FY2024", (still & ~rebuilt & now.out).sum(), 13)
chk("lineages in both years that gained a generator", (~was.gen & now.gen).sum(), 29)
chk("lineages in both years that no longer report one", (was.gen & ~now.gen).sum(), 13)
chk("  of which processed no waste in FY2024", (was.gen & ~now.gen & ~now.thr).sum(), 11)
chk("appearing lineages with a generator", b.gen[E].sum(), 182)
chk("  sharing a municipality code with a disappearing lineage", b.loc[E][b.gen[E]].muni_code.isin(set(a.muni_code[X])).sum(), 98)
large24 = y24[y24.thr & (y24.C >= 300) & (y24.year_started >= 1990)]
chk("300 t/day or more, started since 1990, not generating", (~large24.out).sum(), 0)
# First operating year of each start year reported within a lineage.
working = d[d.thr & (d.C >= 100) & (d.year_started >= 2005)].sort_values("fiscal_year").drop_duplicates("asset_episode_id")
working = working[(working.fiscal_year - working.year_started).abs() <= 1]
chk("facilities whose first operating year is in the records", len(working), 175)
chk("  reporting a generator in that year", working.gen.sum(), 171)
by_lineage = d.sort_values("fiscal_year").groupby("stable_site_id").gen
chk("lineages first observed without a generator", (~by_lineage.first()).sum(), 1223)
chk("  that later reported one", (~by_lineage.first() & by_lineage.max()).sum(), 55)
chk("generators rated 1,950 to 1,999 kW in FY2024", (y24.gen & (y24.K >= 1950) & (y24.K < 2000)).sum(), 28)

# Possible missed links, searched pair by pair within each prefecture.
history = d.sort_values("fiscal_year")
opening = history[history.stable_site_id.isin(set(E))].drop_duplicates("stable_site_id")
closing = history[history.stable_site_id.isin(set(X))].drop_duplicates("stable_site_id", keep="last")


def matches(shift: int) -> list[tuple]:
    found = []
    for new in opening.itertuples():
        for old in closing[closing.prefecture == new.prefecture].itertuples():
            if (new.year_started == old.year_started + shift and new.n_furnaces == old.n_furnaces
                    and 1 <= new.fiscal_year - old.fiscal_year <= 4 and abs(new.C / old.C - 1) <= 0.02):
                found.append((new.stable_site_id, old.stable_site_id, new.muni_code != old.muni_code))
    return found


pairs = matches(0)
chk("possible missed links", len(pairs), 33)
chk("  one to one", float(len({p[0] for p in pairs}) == len({p[1] for p in pairs}) == len(pairs)), 1)
chk("  all with a start year before 2005", (b.loc[[p[0] for p in pairs]].year_started < 2005).sum(), 33)
chk("  other appearing lineages", (~newer(b.loc[E])).sum(), 48)
chk("  municipality code changed", sum(p[2] for p in pairs), 25)
chk("  most matches with shifted start years", max(len(matches(shift)) for shift in (-3, -2, 2, 3)), 2)
renamed = b.rename(index={p[0]: p[1] for p in pairs})
S2, E2, X2 = a.index.intersection(renamed.index), renamed.index.difference(a.index), a.index.difference(renamed.index)
for label, got, want in (("both years", len(S2), 765), ("appearing", len(E2), 249), ("disappearing", len(X2), 553)):
    chk(f"  joined: {label}", got, want)
g0, g1 = a.gen.loc[S2].mean(), renamed.gen.loc[S2].mean()
chk("  joined: continuing part (points)", 100 * (g1 - g0), 2.35, 0.005)
chk("  joined: appearing part (points)", 100 * len(E2) / len(renamed) * (renamed.gen.loc[E2].mean() - g1), 9.23, 0.005)
chk("  joined: disappearing part (points)", 100 * len(X2) / len(a) * (g0 - a.gen.loc[X2].mean()), 7.92, 0.005)

# Extreme case: pair appearing and disappearing lineages inside each municipality,
# trying every one-to-one pairing and keeping the smallest total size difference.
from itertools import permutations  # noqa: E402

partner: dict[str, str] = {}
size_log = lambda rows: np.log(rows.C.clip(lower=1).fillna(1))  # noqa: E731
for code, new in b.loc[E].groupby("muni_code"):
    old = a.loc[X][a.loc[X].muni_code == code]
    if old.empty:
        continue
    few, many, swapped = (new, old, False) if len(new) <= len(old) else (old, new, True)
    x, z = size_log(few).to_numpy(), size_log(many).to_numpy()
    best = min(permutations(range(len(many)), len(few)), key=lambda order: sum(abs(x[i] - z[j]) for i, j in enumerate(order)))
    for i, j in enumerate(best):
        one, other = few.index[i], many.index[j]
        partner[other if swapped else one] = one if swapped else other
joined = b.rename(index=partner)
both_now = a.index.intersection(joined.index)
chk("extreme case: pairs in one municipality", len(partner), 138)
chk("extreme case: continuing part (points)", 100 * (joined.gen.loc[both_now].mean() - a.gen.loc[both_now].mean()), 9.9, 0.05)

# Wrong-unit output and the match with the Ministry's published figures (kWh/t).
wrong = d[d.gen & (d.G > 10 * 8.76 * d.K)]
chk("records with output about 1,000 times too high", len(wrong), 11)
chk("  all in FY2008 and FY2019", wrong.fiscal_year.isin([2008, 2019]).sum(), 11)
chk("  smallest ratio to the maximum output of the generator", float((wrong.G / (8.76 * wrong.K)).min() > 100), 1)
chk("FY2008 generation with them (million MWh)", d.G[d.fiscal_year == 2008].sum() / 1e6, 53, 0.5)
usable = d.drop(wrong.index)
chk("FY2008 generation without them (million MWh)", usable.G[usable.fiscal_year == 2008].sum() / 1e6, 7, 0.5)
MINISTRY = {2005: 177, 2015: 241, 2016: 260, 2017: 273, 2018: 284, 2019: 292, 2020: 307, 2021: 320, 2022: 319, 2023: 326, 2024: 340}
difference = max(abs(1000 * usable.G[usable.fiscal_year == fy].sum() / d.W[d.fiscal_year == fy].sum() / kwh - 1) for fy, kwh in MINISTRY.items())
chk("largest gap to the Ministry's electricity per tonne (%), under 1", float(100 * difference < 1), 1)


def national(rows: pd.DataFrame, year: pd.DataFrame) -> dict[str, float]:
    return {"n": len(rows), "all": rows.G.sum() / year.W.sum(), "cover": rows.W.sum() / year.W.sum(), "own": rows.G.sum() / rows.W.sum(),
            "D": rows.K.sum() / rows.C.sum(), "F": rows.G.sum() / (8.76 * rows.K.sum()), "U": rows.W.sum() / (365 * rows.C.sum()), "G": rows.G.sum() / 1e6}


inside = base.Y.between(0.01, 0.80) & base.F.between(0.02, 1.20)
n5, n24 = (national(base[inside & (base.fiscal_year == fy)], year) for fy, year in ((2005, y5), (2024, y24)))
for label, old_value, new_value, tol in (("n", 267, 404, 0), ("cover", 0.594, 0.797, 0.0005), ("D", 13.90, 18.42, 0.005), ("F", 0.556, 0.533, 0.0005),
                                         ("U", 0.643, 0.555, 0.0005), ("all", 0.171, 0.338, 0.0005), ("own", 0.288, 0.425, 0.0005), ("G", 6.8, 10.4, 0.05)):
    chk(f"Table 9 FY2005: {label}", n5[label], old_value, tol)
    chk(f"Table 9 FY2024: {label}", n24[label], new_value, tol)
ratio = {key: n24[key] / n5[key] for key in n5}
total_log = np.log(ratio["all"])
for key, sign, want, share in (("cover", 1, 1.34, 43.1), ("D", 1, 1.33, 41.3), ("F", 1, 0.96, -6.1), ("U", -1, 1.16, 21.7), ("all", 1, 1.98, 100.0)):
    chk(f"Table 9 ratio: {key}", ratio[key] ** sign, want, 0.005)
    chk(f"Table 9 share of the rise (%): {key}", 100 * sign * np.log(ratio[key]) / total_log, share, 0.05)
kept5, kept24 = (base[inside & (base.fiscal_year == fy)] for fy in (2005, 2024))
chk("Table 2: records in the national split", len(kept5) + len(kept24), 671)
chk("Table 2: lineages in the national split", len(set(kept5.stable_site_id) | set(kept24.stable_site_id)), 482)
for label, rows, fy, want in (("FY2005", kept5, 2005, (260, 3, 4)), ("FY2024", kept24, 2024, (401, 3, 0))):
    late, over = rows.year_started > fy, rows.W / (365 * rows.C) > 1.20
    in_rq2 = rows.stable_site_id.isin(set(s.stable_site_id[s.fiscal_year == fy]))
    chk(f"national split records also in the RQ2 sample, {label}", in_rq2.sum(), want[0])
    chk(f"  start year after {label}", late.sum(), want[1])
    chk("  utilization above 1.20 only", (over & ~late).sum(), want[2])
chk("average generator, change (%)", 100 * (kept24.K.mean() / kept5.K.mean() - 1), 6, 0.5)
chk("average generating facility, change in t/day (%)", 100 * (kept24.C.mean() / kept5.C.mean() - 1), -20, 0.5)
chk("Table 9: factors multiply to the total", ratio["cover"] * ratio["D"] * ratio["F"] / ratio["U"] - ratio["all"], 0, 1e-9)
chk("coverage and generator size together (%)", 100 * (np.log(ratio["cover"]) + np.log(ratio["D"])) / total_log, 84, 0.5)
tonnes = n24["cover"] / n5["cover"] * y24.W.sum() / y5.W.sum()
plate = tonnes / ratio["U"]
chk("rise in gross generation (%)", 100 * (n24["G"] / n5["G"] - 1), 53, 0.5)
chk("waste handled at generating facilities, change (%)", 100 * (tonnes - 1), 4, 0.5)
chk("processing capacity at generating facilities, change (%)", 100 * (plate - 1), 21, 0.5)


def shares(first_years, last_years):
    ends = [national(base[inside & base.fiscal_year.isin(span)], d[d.fiscal_year.isin(span)]) for span in (first_years, last_years)]
    move = {key: np.log(ends[1][key] / ends[0][key]) for key in ends[0]}
    return ends[1]["all"] / ends[0]["all"], {key: 100 * sign * move[key] / move["all"] for key, sign in (("cover", 1), ("D", 1), ("U", -1), ("F", 1))}


times, part = shares((2005, 2006, 2007), (2022, 2023, 2024))
chk("three-year averages: ratio", times, 1.83, 0.005)
for key, want in (("cover", 41.6), ("D", 40.2), ("U", 18.0), ("F", 0.2)):
    chk(f"three-year averages: share of the rise (%), {key}", part[key], want, 0.05)
others = [shares((fy,), (2024,))[1] for fy in range(2006, 2011)]
for key, low, high in (("cover", 40.8, 43.0), ("D", 35.1, 39.8), ("F", -3.8, 16.4)):
    chk(f"single base years FY2006-FY2010, lowest share (%), {key}", min(o[key] for o in others), low, 0.05)
    chk(f"single base years FY2006-FY2010, highest share (%), {key}", max(o[key] for o in others), high, 0.05)
levels = {fy: national(base[inside & (base.fiscal_year == fy)], d[d.fiscal_year == fy])["F"] for fy in range(2005, 2025)}
chk("capacity factor falls every year FY2005-FY2009, and FY2024 lies between", float(levels[2005] > levels[2006] > levels[2007] > levels[2008] > levels[2009] < levels[2024] < levels[2005]), 1)
chk("recorded waste FY2005 (million t)", y5.W.sum() / 1e6, 39.8, 0.05)
chk("recorded waste FY2024 (million t)", y24.W.sum() / 1e6, 30.8, 0.05)
chk("recorded waste fell by more than a fifth", float(y24.W.sum() / y5.W.sum() < 0.8), 1)
v5, v24 = (base[inside & (base.fiscal_year == fy)] for fy in (2005, 2024))
stay5, stay24 = (rows.stable_site_id.isin(S) for rows in (v5, v24))
whole5, whole24 = (year.stable_site_id.isin(S) for year in (y5, y24))


def by_group(top5, top24, bottom5, bottom24, s5, s24, t5, t24):
    """Continuing change, total change, and the two one-year levels of a weighted ratio."""
    level = lambda top, bottom, a, b: top[a].sum() / bottom[b].sum()  # noqa: E731
    total = top24.sum() / bottom24.sum() - top5.sum() / bottom5.sum()
    kept = level(top5, bottom5, s5, t5), level(top24, bottom24, s24, t24)
    return kept, total, level(top5, bottom5, ~s5, ~t5), level(top24, bottom24, ~s24, ~t24)


for label, parts, share in (
    ("throughput coverage", by_group(v5.W, v24.W, y5.W, y24.W, stay5, stay24, whole5, whole24), 67),
    ("generator size", by_group(v5.K, v24.K, v5.C, v24.C, stay5, stay24, stay5, stay24), 70),
    ("MWh per tonne of all waste", by_group(v5.G, v24.G, y5.W, y24.W, stay5, stay24, whole5, whole24), 55),
):
    kept, total, only5, only24 = parts
    chk(f"rise in {label} from appearing and disappearing records (%)", 100 * (1 - (kept[1] - kept[0]) / total), share, 0.5)
# The same split with two other reference levels: the whole fleet of the first year,
# and the average of the two years. Each group is weighted by its share of the denominator.
for label, tops, bottoms, flags, wanted in (
    ("MWh per tonne of all waste", (v5.G, v24.G), (y5.W, y24.W), (stay5, stay24, whole5, whole24), (55.0, 70.4, 69.7)),
    ("throughput coverage", (v5.W, v24.W), (y5.W, y24.W), (stay5, stay24, whole5, whole24), (66.65, 78.3, 77.7)),
    ("generator size", (v5.K, v24.K), (v5.C, v24.C), (stay5, stay24, stay5, stay24), (70.4, 83.0, 78.2)),
):
    all5, all24 = tops[0].sum() / bottoms[0].sum(), tops[1].sum() / bottoms[1].sum()
    out5, out24 = tops[0][~flags[0]].sum() / bottoms[0][~flags[2]].sum(), tops[1][~flags[1]].sum() / bottoms[1][~flags[3]].sum()
    in5, in24 = tops[0][flags[0]].sum() / bottoms[0][flags[2]].sum(), tops[1][flags[1]].sum() / bottoms[1][flags[3]].sum()
    gone, came = bottoms[0][~flags[2]].sum() / bottoms[0].sum(), bottoms[1][~flags[3]].sum() / bottoms[1].sum()
    middle = (all5 + all24) / 2
    results = (came * (out24 - in24) + gone * (in5 - out5), came * (out24 - all5) + gone * (all5 - out5), came * (out24 - middle) + gone * (middle - out5))
    for name, value, want in zip(("Section 4.2 method", "first-year reference", "average reference"), results, wanted):
        chk(f"rise in {label} from turnover (%), {name}", 100 * value / (all24 - all5), want, 0.05)
chk("MWh per tonne, FY2005-only records", only5, 0.107, 0.0005)
chk("MWh per tonne, FY2024-only records", only24, 0.460, 0.0005)
chk("MWh per tonne, both years, FY2005", kept[0], 0.202, 0.0005)
chk("MWh per tonne, both years, FY2024", kept[1], 0.277, 0.0005)
chk("both years: fall in waste (%)", 100 * (1 - y24.W[whole24].sum() / y5.W[whole5].sum()), 24, 0.5)
chk("both years: rise in generation (%)", 100 * (v24.G[stay24].sum() / v5.G[stay5].sum() - 1), 5, 0.5)
w5, w24 = (national(year[year.thr & year.out], year) for year in (y5, y24))
wide = {key: w24[key] / w5[key] for key in w5}
chk("all records with output: rise in generation (%)", 100 * (wide["G"] - 1), 47, 0.5)
for label, got, want, tol in (("records FY2005", w5["n"], 274, 0), ("records FY2024", w24["n"], 410, 0), ("MWh/t FY2005", w5["all"], 0.178, 0.0005), ("MWh/t FY2024", w24["all"], 0.339, 0.0005), ("ratio", wide["all"], 1.90, 0.005),
                              ("coverage share (%)", 100 * np.log(wide["cover"]) / np.log(wide["all"]), 43.7, 0.05), ("generator-size share (%)", 100 * np.log(wide["D"]) / np.log(wide["all"]), 40.0, 0.05),
                              ("utilization share (%)", -100 * np.log(wide["U"]) / np.log(wide["all"]), 22.9, 0.05), ("capacity-factor share (%)", 100 * np.log(wide["F"]) / np.log(wide["all"]), -6.6, 0.05)):
    chk(f"all records with output: {label}", got, want, tol)
close(start)

# --------------------------------------------------------------------------
start = section("8. Raw workbooks read directly, without the parser")
try:
    import openpyxl
    import xlrd

    to_float = lambda v: float(str(v).replace(",", "")) if str(v).replace(",", "").replace(".", "", 1).isdigit() else 0.0  # noqa: E731
    sheet = openpyxl.load_workbook(RAW / "fy2024_incineration.xlsx", read_only=True, data_only=True)["焼却"]
    rows = [r for r in sheet.iter_rows(min_row=7, values_only=True) if r[4] not in (None, "")]
    w24, c24, k24, g24 = ([to_float(r[i]) for r in rows] for i in (6, 17, 25, 27))
    chk("FY2024 workbook: records", len(rows), 1014)
    chk("FY2024 workbook: with generator", sum(k > 0 for k in k24), 417)
    chk("FY2024 workbook: with output", sum(g > 0 for g in g24), 410)
    chk("FY2024 workbook: throughput coverage (%)", 100 * sum(w for w, g in zip(w24, g24) if g > 0) / sum(w24), 80.1, 0.05)
    chk("FY2024 workbook: capacity coverage (%)", 100 * sum(c for c, k in zip(c24, k24) if k > 0) / sum(c24), 70.5, 0.05)
    chk("FY2024 workbook: MWh per tonne of all waste", sum(g for w, g in zip(w24, g24) if w > 0) / sum(w24), 0.339, 0.0005)
    chk("FY2024 workbook: total throughput (million t)", sum(w24) / 1e6, 30.84, 0.005)
    old = xlrd.open_workbook(RAW / "fy2005_incineration.xls").sheet_by_index(0)
    rows = [old.row_values(i) for i in range(1, old.nrows) if str(old.row_values(i)[7]).strip() and str(old.row_values(i)[0]).strip() not in ("", "都道府県名")]
    c05, k05 = ([to_float(r[i]) for r in rows] for i in (16, 21))
    chk("FY2005 workbook: records", len(rows), 1318)
    chk("FY2005 workbook: with generator", sum(k > 0 for k in k05), 285)
    w05, g05 = ([to_float(r[i]) for r in rows] for i in (8, 23))
    chk("FY2005 workbook: MWh per tonne of all waste", sum(g for w, g in zip(w05, g05) if w > 0) / sum(w05), 0.178, 0.0005)
    chk("FY2005 workbook: capacity coverage (%)", 100 * sum(c for c, k in zip(c05, k05) if k > 0) / sum(c05), 56.0, 0.05)
    close(start)
except ImportError as error:  # pragma: no cover
    print(f"   skipped: {error}")

print(f"\nTOTAL: {sum(RESULTS)} of {len(RESULTS)} values match the thesis")
sys.exit(0 if all(RESULTS) else 1)
