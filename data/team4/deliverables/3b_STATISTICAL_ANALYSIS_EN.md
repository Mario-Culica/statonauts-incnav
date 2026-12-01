# Statistical analysis: dissemination of statistics on displaced persons in Romania

*English translation of `3b_ANALIZA_STATISTICA_RO.md`.*

> **Methodology note.** The hypothesis tests H1–H6 test facts about the published data, so they do not depend on the scoring method. Only H7 (sensitivity of the score) and the D3 remark under H3 depend on it: they are kept here on the **v1 baseline** (49.8). For the current method, v2.2, the equivalent is the Monte Carlo and Sobol analysis: Romania 35.5, 90% interval 19.2–51.4, P(≥ 50) = 0.07; the weights between the three indicators explain about 90% of the variance, the choice of statistics 7%, the lag thresholds none (`analysis/v2/rezultate_v2.json`, `3_FULL_ANALYSIS_EN.md` §1 and §5).

> **Indicator structure.** The score comes from 3 indicators: I1 Availability and findability (D1, D7), I2 Open, documented format (D2, D5, D6), I3 Timeliness and detail (D3, D4). The tests below work on the 7 components D1–D7.

Data accessed on 24.11.2026. The code is in `analysis/statistica.py`, and the full results (CSV, PNG, JSON) are in `analysis/statistica/`.
To reproduce:
```bash
analysis/.venv/bin/python analysis/statistica.py
```
It runs in the project's virtual environment, with numpy 2.0, scipy 1.13, statsmodels 0.14 and PyMuPDF. Fixed seed: 2026.

**The significance level** is α = 0.05, with a Holm correction for the family of 8 tests. H1 is post-hoc: we formulated it after seeing the data. Besides the p-value, we report an **effect size** and a **confidence interval** for each hypothesis.

---

## Summary

| | Hypothesis | Main test | Result | Conclusion |
|---|---|---|---|---|
| H1 | The IGI open-data file (CA sheet) covers only Ukrainian citizens, without saying so | exact McNemar; signed Wilcoxon | 20 of 22 months match UA; one-sided McNemar p = 6.1·10⁻⁵ (two-sided 1.2·10⁻⁴), p_Holm = 3.0·10⁻⁴ | **Confirmed**, with a temporary exception (Jul–Aug 2026) |
| H2 | Romania's Eurostat temporary-protection series is a cumulative count, not a stock | binomial and beta-binomial on decreases; OLS Δstock ~ grants, joint test a = 0, b = 1, HAC errors | Pure cumulation is rejected (F = 25.8, p = 1.7·10⁻⁸; robust to HAC); the mean net difference of ~419/month is not “exits” | **Rejected in its strong form**; “zero decreases” becomes exploratory (beta-binomial P = 0.13) |
| H3a | Monthly publication is faster than weekly publication | Mann–Whitney; bootstrap on batches | p = 0.27 on files (0.13 on batches); CI of the difference [−8; +18] days | **Inconclusive** (it does not prove equality either) |
| H3b | Monthly publication is more regular | exact Fisher | p = 0.026; p_Holm = 0.077 | **Not significant after Holm** |
| H4 | IGI annual totals differ from Eurostat beyond the rounding error | deterministic rounding bound | 2023 (+57) and 2024 (+67) exceed the maximum possible bound (±24 on integer values) | **Confirmed** for 2023–2024 (deterministic argument) |
| H5 | IGI files publish unprotected small cells (1–4 persons) | Wilson; Fisher | 81% of the non-zero cells in the CA sheet | **Confirmed descriptively** (a screening flag, not a demonstrated risk) |
| H6 | (Data Use) Source attribution fell from SNI 2021–2024 to SNI 2026–2030 | exact Fisher; Newcombe CI | v1 rule invalidated by double coding (κ = 0); v2 rule: 0/1 → 3/15 | **Withdrawn** |
| H7 | Which component determines the dimension category (v1) | Dirichlet Monte Carlo; Spearman ρ; analytical moments | with the ODIN cap: D2 (ρ = −0.59) and D4 (ρ = −0.46); P(score ≥ 50) = 0.51 | The v1 category is on the threshold; the weights explain ~95% of the variation (v1 baseline; v2.2: weights explain ~90% of the variance, P(≥ 50) = 0.07) |

> **Updated at the audit of 28.11.2026.** All figures below were reproduced with Python 3.12 on the snapshot of 24.11.2026 (`analysis/audit/reproducere_comparatie.json`). The corrections to the earlier version are in `deliverables/AUDIT_REPORT.md`; the earlier version is kept in `_legacy/2026-11-27_inainte_de_audit/deliverables/`. Tests H1–H6 were formulated after a first look at the data, so they are **post-hoc**; the Holm correction does not remove this bias.

---

## H1. The undocumented subpopulation in the IGI open-data file

**Question:** what does the “CA” sheet (asylum applications) in IGI's monthly files on data.gov.ro measure?
- **H0:** the sheet matches the Eurostat total and the subtotal for Ukrainian citizens equally well.
- **H1:** the sheet systematically matches the subtotal for Ukrainians better.

**Data:** 22 months (Jan 2025 – Oct 2026), compared with Eurostat `migr_asyappctzm` (citizen = TOTAL and UA).

**Method:**
- Eurostat rounds values to multiples of 5 (stated explicitly in the ESMS metadata: “Data are rounded to the nearest 5”). The true values are integers, so the true value lies in [v − 2; v + 2]. A month “matches” a source if |IGI − Eurostat| ≤ 2.
- **Exact McNemar** on the discordant pairs: the months that match only UA, against those that match only the total.
- **Signed Wilcoxon** on |IGI − total| against |IGI − UA|.
- **Agreement:** Lin's concordance correlation coefficient (CCC), with a bootstrap CI (10,000 samples), and **Bland–Altman** analysis.

**Results:**
- **Matches:** with UA in 20 of 22 months, with the total in 2 of 22. Exact McNemar: b = 20, c = 2. The p-value of 6.1·10⁻⁵ is **one-sided** (the direction “closer to UA” was chosen after looking at the data); two-sided, p = 1.2·10⁻⁴. p_Holm (family of 8 tests) = 3.0·10⁻⁴.
- **Time dependence:** the 22 months are not independent. A circular block bootstrap with blocks of 3 and 6 months gives a 95% CI of [0.73; 1.00] for the share of months compatible with UA (`audit_results.json`).
- **Wilcoxon:** W = 239, p = 2.6·10⁻⁵.
- **Mean absolute error:** 6.2 applications against UA, 81.8 applications against the total.
- **Bland–Altman:**
  - against the total: bias −81.5, with limits of agreement [−165; +2];
  - against UA: bias +5.1, where the bias comes from the two anomalous months.
- **The two exceptions are July and August 2026.** In these months the sheet follows the total (31 vs 30; 527 vs 525), then returns to UA (September: 303 vs 305 UA, with 435 in total).
- **Independent confirmation:** IGI's 2025 Analysis reports “37 asylum applications by Ukrainian citizens” in 2025, exactly the sum of the 12 files.

**Interpretation:**
- The null hypothesis is rejected: the CA sheet is the **Ukrainian subpopulation**, and this is not stated in the file, in the dataset title or in the portal description.
- In addition, **the coverage changes temporarily** in July–August 2026 with no note, then returns to Ukrainians in September and October. It is not a permanent change: a temporary-window model describes the series exactly, while a single PELT change point describes it wrongly (`audit_v2_rezultate.json`, A1). Read as a total, the file undercounts October 2026 by 44%.
- A user who reads the file as a total would undercount 2025 asylum applications by **96.9%**.

![H1](../analysis/statistica/H1_subpopulatie.png)

---

## H2. The temporary-protection stock: a real stock or a cumulative count?

**Question:** Eurostat defines the series `migr_asytpsm` as an end-of-month stock. For Romania, the December 2025 value (201,890) equals the figure that IGI describes as permits “issued/re-issued since the start of the conflict”. Is the series in fact a cumulative count?
- **H0:** Romania's series behaves like the stocks of the other countries.
- **H1:** the series never decreases and grows exactly with the grants, so it is a cumulative count.

**Data:**
- `migr_asytpsm` (stock) and `migr_asytpfm` (monthly grants) for 31 countries, March 2022 – September 2026;
- 54 monthly transitions for Romania.

**Method:**
1. **H2a.** We computed the share of months in which the stock decreases, for each country. We then used a **binomial test** for the probability that Romania has 0 decreases in 54, if it had the same rate of decrease as the other countries.
2. **H2b.** We computed the ratio *final stock ÷ Σ grants*, that is, what share of those who received temporary protection are still in the stock.
3. **H2c.** We estimated an OLS regression ΔStock_t = a + b · Grants_t. A pure cumulative count would have a = 0 and b = 1. The intercept a estimates the monthly exits from the stock.

**Results:**
- **H2a:**
  - Romania: 0 decreases in 54.
  - Rate of decrease in the other countries: 12.0% (pooled), with a median across countries of 7.3%.
  - P(0 decreases | H0) = 0.001 (pooled) or 0.017 (median); p_Holm = 0.003.
  - **However,** Greece and Hungary also have 0 decreases.
- **H2b:**
  - Romania: 0.93.
  - Other countries: median 0.74, with IQR [0.49; 0.89].
  - Romania is at the **87th percentile**, so it is not an extreme case: Spain 0.97, Greece 0.996.
- **H2c:**
  - b = 1.02, with 95% CI [0.99; 1.05], and R² = 0.99.
  - Intercept a = −419, with 95% CI [−569; −269], so **significantly different from 0**.

- **Joint test (audit of 28.11.2026):** the pure cumulation hypothesis (a = 0 and b = 1 together) is rejected: F(2, 52) = 25.8, p = 1.7·10⁻⁸; with Newey–West HAC errors (lags 1, 3, 6), p < 10⁻¹². The residuals show no autocorrelation (Durbin–Watson 1.85; Ljung–Box p = 0.97) and no heteroscedasticity (Breusch–Pagan p = 0.69). The result holds without the first 3 months of the crisis and without the influential observations (Cook).
- **Heterogeneity between countries:** the binomial test on decreases (p = 0.001) assumes that all countries have the same probability of a decrease. A beta-binomial model, which lets countries differ, gives P(0 decreases in 54 months) = 0.13. “Zero decreases” is therefore not a rare event.

**Interpretation:**
- The stock–flow identity: S_t = S_{t−1} + G_t − E_t + A_t (grants, exits, adjustments). Aggregate data identify only G_t − ΔS_t = E_t − A_t, not the exits separately.
- The series **is not a pure cumulative count**. From the regression, G_t − ΔS_t ≈ 419 − 0.02·G_t: a mean net difference of about 419 per month, which may be exits, revisions or administrative adjustments. They are **not** “419 exits per month”.
- The “cumulative” hypothesis is rejected, and the null hypothesis of stock-like behaviour **cannot** be rejected.
- What remains valid:
  1. **The ratio of stock to cumulative grants** is high: 0.93, above 87% of the countries (we do not call it a “retention rate”, because we do not follow persons).
  2. The two official figures **contradict each other in their wording**. IGI calls 201,890 a cumulative count, Eurostat publishes it as a stock. And in 2024 IGI reports 162,147, against 179,735 at Eurostat, a difference of −9.8% (see H4).
- A correction to our earlier conclusion: the problem is one of **metadata and coherence**, that is, what each figure means. We cannot claim that the series is computed wrongly.

![H2](../analysis/statistica/H2_stoc_cumul.png)

---

## H3. Timeliness and regularity of publication on data.gov.ro

**Question:** did the move from weekly files (2022–2024) to monthly files (2024–2026) improve the speed and regularity of publication?

**Data:** 83 weekly files and 27 monthly files. The lag is the number of days between the end of the period and the creation date of the dataset on the portal (CKAN metadata).

**Results:**
- **Speed (H3a):**
  - Median lag: 24 days for the weekly files, 17 for the monthly ones.
  - One-sided Mann–Whitney: U = 1211, **p = 0.27**. On batches (the 83 weekly files were uploaded on 22 dates), p = 0.13; bootstrap on publication dates: the difference in medians weekly − monthly = 7 days, 95% CI [−8; +18]. The test on files treats the batches as independent observations (pseudoreplication).
  - The Hodges–Lehmann estimator of the difference: 3 days, with a bootstrap CI [−5; +12]. Cliff's δ = 0.08, a negligible effect.
  - Share published within ≤ 30 days: 58% weekly, against 70% monthly. Fisher p = 0.18.
  - The monthly series has no trend: Kendall τ = −0.18, p = 0.20; Theil–Sen slope −0.65 days/month, with CI [−2.3; +0.3].
- **Regularity (H3b):**
  - The weekly series covers 83 of 97 weeks (85.6%, CI [77%; 91%]).
  - The monthly series covers 27 of 27 months.
  - Fisher p = 0.026; after the Holm correction on the family of 8 tests, p = 0.077 (not significant at α = 0.05). The earlier version of the report gave 0.051, from a smaller family; the correct value is the one in `statistica/teste_primare_holm.csv`.
- **Batch uploads:** in the weekly regime, 3.8 datasets on average were uploaded on the same date, that is, 83 datasets on only 22 distinct dates.

**Interpretation:**
- **We have no evidence that publication became faster**, but no evidence that the speed is the same either: the result is inconclusive. The claim “faster after 2024” must be removed.
- Regularity looks better, but the difference does not stay significant after Holm.
- For component D3 (v1), the computed value of 100 rests on a single monthly series. That is why it entered the v1 score capped at D1 (66.7). Calculation variants (audit): mean over releases 97.2; mean over all 6 applicable series 50 (score 47.5, still “low”). In v2.2, D3 is computed per statistic, with lag thresholds by periodicity: D3 = 12.5.

![H3](../analysis/statistica/H3_actualitate.png)

---

## H4. Coherence of annual totals: IGI, Eurostat and UNHCR

**Question:** do the annual figures published by IGI differ from Eurostat's by more than rounding can explain?

**Model:**
- The Eurostat annual total is the sum of 12 monthly values rounded to the nearest multiple of 5 (the rule is stated in the Eurostat metadata).
- **Deterministic argument (audit of 28.11.2026):** the true values are integers, so the monthly error is in {−2, …, 2} and the annual error is at most **±24**. The continuous approximation (±2.5 per month) gives ±30 and overestimates the bound.
- The original z-test (σ = 5) is kept as a historical analysis. For |diff| > 24 the event has probability exactly 0 under the rounding model, so p-values of the order of 10⁻³⁰ or 10⁻⁴¹ have no numeric meaning; the correct conclusion is deterministic.

| Year | IGI | Eurostat | UNHCR | IGI − Eurostat | z (historical) | Beyond the ±24 bound? | IGI vs UNHCR |
|---|---|---|---|---|---|---|---|
| 2022 | 12,369 | 12,360 | 12,524 | +9 | 1.8 | no | −1.2% |
| 2023 | 10,157 | 10,100 | 10,312 | +57 | 11.4 | **yes** | −1.5% |
| 2024 | 2,467 | 2,400 | 2,664 | +67 | 13.4 | **yes** | −7.4% |
| 2025 | 1,199 | 1,185 | 1,167 | +14 | 2.8 | no | +2.7% |

For temporary protection:

| Point in time | IGI | Eurostat | Difference |
|---|---|---|---|
| December 2023 | 146,020 | 145,850 | +0.1% |
| 2024 | 162,147 | 179,735 | **−9.8%** |
| December 2025 | 201,890 | 201,890 | 0 |

**Interpretation:**
- **Asylum applications:** in 2023 and 2024 the differences exceed the maximum possible rounding bound (±24), so they are not rounding artefacts. This is an arithmetic certainty, not a probability; the difference stays small in relative terms (0.6% and 2.8%), so it is detectable but of limited practical relevance.
  - The Eurostat metadata say that Romania does not include persons in the Dublin procedure. This explains the positive sign of the difference (IGI > Eurostat), but its size cannot be checked from what is published.
  - **Three official sources give three different figures** for the same indicator. The IGI–UNHCR difference reaches −7.4% in 2024.
- **Temporary protection:** the 2024 difference (−17,588 persons) is not explained by the published metadata.

![H4](../analysis/statistica/H4_coerenta.png)

---

## H5. Small cells published without protection (do no harm)

**Data:** all 27 IGI monthly files, the PT and CA sheets, with the tables by sex and by age group: 108 cells.

**Results:**

| Sheet | Non-zero cells | Cells with 1–4 persons | Share | 95% CI (Wilson) |
|---|---|---|---|---|
| CA (asylum) | 42 | 34 | **81.0%** | [66.7%; 90.0%] |
| PT (temporary protection) | 54 | 0 | 0% | [0%; 6.6%] |
| Total | 96 | 34 | 35.4% | [26.6%; 45.4%] |

- The difference between the sheets is significant: Fisher p = 1.1·10⁻¹⁸.
- For comparison, Eurostat rounds all values to 5, so it does not publish cells of 1–4 persons.

**Interpretation:** in the asylum sheet, four in five non-zero values describe groups of 1–4 persons, by sex and age, in a single month. The risk of identification is real, especially for the groups of minors. Indicator D4 must be accompanied by a data-protection flag.

![H5](../analysis/statistica/H5_celule_mici.png)

---

## H6. The Data Use extension: source attribution in national strategies

**Data:**
- SNI 2021–2024 (Annex 1 to Government Decision 884/2021);
- SNI 2026–2030 (Annex 1, Ministry of Internal Affairs).

**Method:**
- We automatically selected the sentences that contain a figure and a term about asylum, refugees, protection, statelessness or Ukrainians. We excluded references to legal acts.
- We classified each sentence by whether it attributes a source (source, according to data, Eurostat, INS, UNHCR, IGI).
- **Tests:** exact Fisher; Newcombe CI for the difference of proportions.

**Results:**

| Document | Sentences with a source / total | Share | 95% CI |
|---|---|---|---|
| SNI 2021–2024 | 27 / 48 | 56.3% | [42.3%; 69.3%] |
| SNI 2026–2030 | 7 / 90 | 7.8% | [3.8%; 15.2%] |

- The difference is **48.5 percentage points**, with CI [32.7; 62.1].
- OR = 15.2, Fisher p = 7.8·10⁻¹⁰.
- Neither strategy cites Eurostat.

**Interpretation and limits:**
- **The result above was WITHDRAWN after double coding.** We coded the 50 sentences in the sample by hand:
  - all 14 sentences marked automatically as “attributed” were action-plan fields, *“Responsabil: MAI prin IGI”* (“Responsible: Ministry of Internal Affairs through IGI”), not source citations (kappa = 0);
  - only 4 of 50 were statistical claims.
- With the corrected rule (`../analysis/data_use_rules.py`):
  - SNI 2021–2024 has 1 statistical claim, with no source;
  - SNI 2026–2030 has 15, of which 3 have a source;
  - the AMIF National Programme has 8, with no source.
- The strategies cannot be compared. The remaining conclusion is that policy documents use few figures about these populations and rarely say where they come from.
- The v2 rule was adjusted on the same sample, so a new, human-coded sample is needed.

![H6](../analysis/statistica/H6_data_use.png)

---

## H7. Sensitivity of the dimension score (v1 baseline)

*This section was computed on v1 (49.8). The v2.2 equivalent is the Monte Carlo and Sobol analysis in `METHODOLOGY_AUDIT_V2.md` §5: 90% interval 19.2–51.4, P(≥ 50) = 0.07, with the indicator weights as the largest source of variance (Sobol total effect 0.90 for Romania).*

**Method:** we generated 20,000 sets of Dirichlet(1,…,1) weights and computed the Spearman correlation between the weight of each component and the dimension score.

**Results (with the ODIN cap on D3, regenerated at the audit):**
- P(score ≥ 50, that is “high”) = 0.51; 5–95% interval: [40.0; 58.7] (statistica.py). The main simulation in pipeline.py, which also varies the thresholds and the partial codes, gives [39.7; 58.9] and P = 0.50.
- **Analytical check:** for Dirichlet(1,…,1) weights, the mean score is exactly the mean of the components (49.84), and the standard deviation is √(Σ(dᵢ − d̄)²/(K(K+1))) = 5.67; the simulation gives 5.69.
- The components that pull the score **down** are D2 (ρ = −0.59) and D4 (−0.46); those that push it up are D1 (+0.39), D3 (+0.38) and D5 (+0.34).
- The weights explain about 95% of the score variation; partial coding, about 3%.
- The threshold matters: P(score ≥ 47.5) = 0.67, P(score ≥ 52.5) = 0.34.

**Interpretation:**
- Spearman correlations are not independent causal contributions (Dirichlet weights sum to 1).
- With the cap, D3 no longer dominates. The v1 category stays on the threshold, so we report the **profile** (3 indicators, 7 components), not only the category. The interval is one of methodological uncertainty, not a statistical confidence interval.
- **History:** without the cap, the same simulation gave P = 0.70, ρ(D3) = +0.72 and [41.9; 68.9]; in the pipeline, 0.68 and [41.5; 69.2]. The two figures come from different simulations (statistica.py weights only; pipeline.py weights, thresholds and codes) and cannot be compared directly.

![H7](../analysis/statistica/H7_sensibilitate.png)

---

## What the analysis changes in our proposal

1. **D5 (metadata) and D6 (coherence)** have the strongest statistical evidence (H1, H4). They deserve to be at the centre of the presentation.
2. The finding on temporary protection is **reworded**. We no longer say “the stock is a cumulative count”, but: the published definitions contradict each other, and a 9.8% difference in 2024 remains unexplained.
3. **D3** must be presented with caution: the improvement in speed is not significant, and the improvement in regularity is borderline.
4. A **data-protection flag**, supported by H5, is added next to D4.
5. **Data Use** stays an extension (bonus), validated by double coding.

## General limitations

- The samples are small: 22 months for H1, 27 monthly files for H3, 4 years for H4. Exact and non-parametric tests were chosen for this reason.
- Eurostat values are rounded and may be revised. We used the version published on the access date.
- H2 compares countries with different reporting practices. The comparison is descriptive, not causal.
- H6 was withdrawn after double coding; the corrected rule must be validated on a new sample.
- The Holm correction was applied to the family of 8 tests (H1 post-hoc). The other analyses (CCC, Bland–Altman, trend, H7) are descriptive.
