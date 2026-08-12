# Regional Minimum Wages and Informal Employment in Vietnam: Province-Year Evidence from 2018–2024

## Abstract

This study examines the association between Vietnam's regional minimum wage policy and informal employment using a balanced panel of all 63 provinces from 2018 to 2024. The analysis combines province-level informal employment rates, CPI-adjusted regional minimum wage exposure, and local labor-market controls. Because the data provide neither an untreated comparison group nor a clearly exogenous policy shock, the empirical strategy is deliberately diagnostic rather than strongly causal. We first estimate pooled ordinary least squares, province fixed-effects, year fixed-effects, and two-way fixed-effects models. We then diagnose nonlinear relationships and use Double/Debiased Machine Learning (DML) for flexible nuisance adjustment and Causal Forest DML (CRF) for exploratory heterogeneity analysis. The results reveal a systematic divide by source of variation. Specifications relying mainly on between-province comparisons estimate negative associations between real minimum wages and informal employment, whereas province fixed-effects and two-way fixed-effects specifications estimate positive within-province associations. Main DML estimates are negative and relatively stable across learners, seeds, folds, and cross-fitting choices, but become weak and sign-unstable when province indicators are included. CRF estimates are broadly negative but statistically uncertain and sensitive in magnitude. Approximately 95 percent of treatment variation is between provinces, leaving limited information for within-province estimation. The findings therefore demonstrate specification- and variation-source sensitivity rather than a definitive causal effect.

**Keywords:** minimum wage; informal employment; Vietnam; fixed effects; double machine learning; causal forest

## 1. Introduction

Minimum wage policy may affect formal and informal labor markets through several competing channels. A higher wage floor can increase earnings for covered workers, alter firms' hiring incentives, change the relative cost of formal employment, and shift workers among formal work, informal work, self-employment, unemployment, and inactivity. These mechanisms are particularly important in developing economies, where informal employment represents a substantial share of the workforce and enforcement capacity differs across locations and sectors. The sign of the relationship between minimum wages and informal employment is therefore theoretically ambiguous and ultimately empirical.

Vietnam provides a useful setting in which to study this relationship. The country operates a regional minimum wage system in which local administrative areas are assigned to four wage regions. Region I has the highest statutory floor and Region IV the lowest. Nominal wage floors change at irregular intervals, while inflation changes their real value. The 2018–2024 period also includes the COVID-19 disruption, nominal wage freezes, and subsequent policy revisions. Together, these features generate variation in regional minimum wage exposure across space and time.

This study asks whether regional minimum wage exposure is associated with province-year informal employment rates in Vietnam during 2018–2024. It contributes a recent, reproducible panel that combines informal employment outcomes, regional minimum wage data, CPI adjustment, and province-level economic and labor-market controls. Its primary contribution is not a new causal identification strategy. Instead, it documents how the estimated relationship changes when the analysis moves from between-province comparisons to within-province comparisons and from linear adjustment to flexible nuisance estimation.

The central empirical result is a sign reversal. Pooled and year fixed-effects models estimate negative associations: provinces exposed to higher real minimum wages tend to have lower informal employment rates conditional on observed controls. Province fixed-effects and two-way fixed-effects models estimate positive associations using changes within provinces. Main DML estimates reproduce the negative pattern, but the main DML specification also relies heavily on between-province variation. When province indicators are added to the DML nuisance functions, the estimated signal becomes weak and unstable. Flexible methods therefore do not resolve the disagreement between linear panel specifications. Rather, they confirm that the disagreement is driven primarily by province heterogeneity and thin within-province treatment variation.

The remainder of the paper reviews the relevant literature, describes the data and treatment construction, sets out the empirical framework, presents nonlinearity diagnostics and estimates, and discusses the implications and limitations of the evidence.

## 2. Literature and research gap

The minimum wage literature examines employment, wages, hours, wage distributions, poverty, household welfare, formal employment, informal employment, and self-employment. Common empirical approaches include fixed-effects models, difference-in-differences and event studies, border comparisons, distributional methods, and unconditional quantile or RIF regressions.

Pérez Pérez (2020) provides the closest international methodological benchmark. The study examines formal- and informal-sector responses to an unexpected increase in Colombia's real minimum wage following an inflation forecast error. Its treatment intensity varies across city-industry cells, and its identification rests on a shock-based design. The present study adopts the emphasis on treatment intensity and formal–informal labor-market outcomes, but it does not have a comparable shock and does not claim equivalent identification strength.

For Vietnam, Del Carpio et al. examine minimum wages, employment, wages, self-employment, and welfare using enterprise and household survey data from 2006, 2008, and 2010. Nguyen Viet Cuong provides more recent evidence using Labor Force Survey data from 2012 to 2020 and fixed-effects designs. These studies establish the Vietnamese institutional context and relevant adjustment channels. However, they do not center the province-year informal employment rate during 2018–2024.

The present study addresses a narrower gap. First, it provides recent aggregate evidence covering all provinces during 2018–2024. Second, it directly studies the informal employment rate. Third, it formally diagnoses nonlinear nuisance relationships before introducing flexible estimators. Finally, it organizes the comparison among estimators according to the variation they use. This last distinction is important because applying machine learning does not by itself solve policy endogeneity or create exogenous variation.

## 3. Data

### 3.1 Panel construction

The analysis uses a balanced panel of 63 provinces observed annually from 2018 to 2024, yielding 441 province-year observations. The panel contains no duplicate province-year records and no missing values in the required variables. Informal employment and labor-market controls are combined with regional minimum wage schedules and CPI data.

The main outcome is `informal_rate`, measured in percentage points at the province-year level. The preferred treatment is `log_real_min_wage`, the logarithm of the CPI-adjusted regional minimum wage. `real_min_wage` is retained as a level-scale robustness measure. `min_wage_growth`, the year-over-year growth of the real minimum wage by wage region, is exploratory because much of its variation is absorbed by year effects.

The control vector contains the unemployment rate, labor productivity, the trained-labor rate, and the logarithm of employed persons. These variables capture local labor-market conditions, economic structure, human capital, and employment scale. The level and logarithm of employed persons are not included together.

### 3.2 Treatment construction

Nominal minimum wages are assigned by wage region and year. The 2022 and 2024 policy values in the raw input are annualized averages reflecting six months at the old statutory level and six months at the new level. CPI is rebased to 2018, and the real minimum wage is calculated as

```text
real_min_wage = min_wage_nominal / cpi_2018_base × 100.
```

The logarithmic treatment is the natural logarithm of this real value. Growth is calculated within wage region over time, with 2018 set to zero as the base year.

Treatment varies coarsely because each year contains four regional wage values. Variance decomposition indicates that approximately 95 percent of the variation in the preferred treatment is between provinces rather than within provinces over time. This feature is central to the interpretation of every model below.

### 3.3 Measurement limitations

The statutory system is defined below the province level: districts, towns, and provincial cities within the same province can belong to different wage regions. The current panel maps a single wage-region exposure to each province-year. Many province-year mappings therefore represent mixed district-region cases. This approximation introduces treatment measurement error and prevents the analysis from capturing within-province exposure intensity precisely.

The outcome is also aggregate. Province-year informal employment rates cannot reveal individual transitions among formal employment, informal employment, self-employment, unemployment, and inactivity. All interpretations are therefore regional rather than worker-level.

## 4. Empirical framework

### 4.1 Linear panel models

For province *i* in year *t*, the baseline relationship is

```text
informal_rate_it = βD_it + γ′W_it + α_i + δ_t + ε_it,
```

where *D* is one treatment measure, *W* is the control vector, and the inclusion of province effects `α_i` and year effects `δ_t` depends on the specification. We estimate pooled OLS, year fixed effects, province fixed effects, and two-way fixed effects (TWFE). Standard errors are clustered by province.

These models answer different descriptive questions. Pooled OLS combines between- and within-province information. Year fixed effects remove common annual shocks but continue to rely mainly on differences between provinces. Province fixed effects remove time-invariant provincial heterogeneity and use changes within provinces. TWFE additionally removes common year shocks. TWFE is the main linear panel benchmark, but it is not treated as causal proof.

### 4.2 Double machine learning

DML is implemented as a partialling-out estimator. Flexible learners estimate the outcome nuisance function `E[Y|W]` and treatment nuisance function `E[D|W]`; theta is then estimated from the residualized outcome and treatment. The main specification includes the four controls and year indicators, but not province indicators. Stability is assessed across ridge regression, random forest, and gradient boosting; seeds 42, 123, and 2024; fold-level estimates; and K values of 2, 5, and 10.

A second DML variant adds province indicators to the nuisance functions. This specification is closer to TWFE in its use of within-province variation. Comparing the two DML variants helps distinguish sensitivity to functional form from sensitivity to the source of variation.

### 4.3 Causal forest

CRF is used only for exploratory heterogeneity analysis. It supports continuous treatment and uses grouped cross-fitting so that a province does not appear in both nuisance-training and evaluation folds. The heterogeneity features are the four labor-market controls. Given the sample size and coarse treatment variation, individual conditional effects are not interpreted as reliable province-level causal estimates.

## 5. Nonlinearity diagnostics

Raw LOWESS plots show curvature in the relationships between informal employment and the log real minimum wage, unemployment, labor productivity, and employment scale. Residualized LOWESS plots continue to show curvature after controlling for observed variables and year effects, although the departure from linearity becomes smaller once province effects are included.

Formal Ramsey RESET tests reject linearity for all six combinations of the log and level treatments with pooled, year fixed-effects, and TWFE specifications. For the log treatment, RESET p-values are approximately 0.00008 in the pooled model, 0.00007 with year effects, and 0.0035 under TWFE. However, Wald tests do not reject the treatment-squared term alone. Instead, squared-control terms are jointly significant in pooled and year fixed-effects specifications. This indicates that the strongest nonlinear structure lies in the relationship between controls and the outcome rather than in a simple quadratic treatment effect.

Predictive comparisons lead to the same conclusion. Random forest and gradient boosting produce cross-validated RMSE values of approximately 5.66 and 5.62, compared with 7.37 for linear regression. Their R-squared values are approximately 0.81, compared with 0.67 for the linear model. Labor productivity contributes substantially more predictive importance than the treatment. These diagnostics motivate flexible nuisance adjustment but do not constitute evidence of a causal effect.

## 6. Results

### 6.1 Baseline estimates

The baseline estimates for `log_real_min_wage` show a clear sign reversal.

| Model | Estimate | 95% confidence interval | p-value | Variation emphasized |
|---|---:|---:|---:|---|
| Pooled OLS + controls | −44.84 | [−74.93, −14.75] | 0.0035 | Between + within |
| Year FE + controls | −48.18 | [−80.84, −15.53] | 0.0039 | Primarily between |
| Province FE + controls | +13.91 | [+4.63, +23.20] | 0.0034 | Within province |
| TWFE + controls | +13.33 | [+0.77, +25.88] | 0.0375 | Within province, net of year shocks |

The level treatment produces the same pattern: negative estimates in pooled and year fixed-effects models, followed by positive estimates in province fixed-effects and TWFE models. For `min_wage_growth`, the TWFE estimate is imprecise and statistically insignificant.

The sign reversal is more informative than any single coefficient. Between-province comparisons indicate that provinces in higher wage regions tend to have lower informal employment after conditioning on observed controls. Within-province specifications indicate a positive association between changes in real minimum wage exposure and changes in informal employment. The between estimates may reflect omitted time-invariant provincial characteristics such as urbanization, industrial structure, migration, or enforcement. The within estimates rely on a thin margin of treatment variation. Neither side of the reversal automatically identifies a causal effect.

### 6.2 DML estimates

The main DML estimate for `log_real_min_wage` is −33.34. All nine main estimates are negative, 44 of 45 fold-level estimates are negative, and the K-sweep remains negative across K = 2, 5, and 10. The average p-value across the main runs is approximately 0.029, although confidence intervals include zero in 22 percent of runs and magnitudes differ across learners. A 10 percent difference in the real minimum wage corresponds mechanically to an association of approximately 3.3 percentage points lower informal employment in this specification. This calculation is specification-conditional and not causal.

The level treatment behaves similarly. By contrast, `min_wage_growth` is unstable across learners and K choices, and all main confidence intervals include zero.

When province indicators are added to DML, the log-treatment mean falls to −1.87, estimates range from −14.63 to +14.09, signs differ across learners, the average p-value rises to approximately 0.31, and 78 percent of confidence intervals include zero. The level treatment shows the same collapse. The stable negative main DML result is therefore carried primarily by between-province variation. Once time-invariant province heterogeneity is absorbed, the remaining within-province information is insufficient for a stable flexible estimate.

### 6.3 Exploratory heterogeneity

CRF estimates for the log treatment are negative across the reported seeds, with average effects ranging approximately from −17.2 to −1.9. Nevertheless, confidence intervals include zero in all main seed runs, and magnitudes are sensitive to the random seed and tuning choices. Observation-level conditional effects are noisy.

Descriptive group comparisons suggest that negative associations may be stronger in provinces with lower labor productivity or lower trained-labor rates. These patterns are economically plausible but remain exploratory. The forest uses the same mainly between-province variation as the main DML specification and therefore inherits the same identification limitations.

## 7. Discussion

The methods should be compared by the variation they exploit rather than ranked by technical sophistication. Pooled OLS, year fixed effects, main DML, and CRF all lean heavily on between-province differences and produce negative estimates. Province fixed effects and TWFE absorb persistent provincial characteristics and produce positive linear estimates. DML with province indicators also targets within-province information but becomes weak and sign-unstable.

This alignment shows that machine learning does not overturn the panel evidence. Instead, it clarifies why the estimates disagree. Detectable nonlinearity is concentrated in nuisance relationships, so flexible adjustment is useful. Yet functional form is not the main explanation for the sign reversal. The decisive issue is that treatment exposure is closely tied to persistent differences among provinces and changes relatively little within a province over seven years.

The findings therefore support two limited conclusions. First, regional minimum wage exposure and informal employment are systematically associated in the province-year data. Second, the direction of that association depends on whether the analysis compares provinces or follows changes within them. The present design cannot determine which relationship represents the causal policy effect.

## 8. Limitations and future research

Several limitations constrain interpretation. The panel contains aggregate rather than individual data. Treatment is approximated at province level even though wage regions can differ across districts. There is no untreated group, and the short panel does not provide a strong pre-policy period for an event-study design. COVID-era disruptions may not be fully captured by year effects and observed controls. Most importantly, approximately 95 percent of treatment variation is between provinces, making within-province estimates fragile and between-province estimates vulnerable to omitted provincial characteristics.

DML does not solve these identification problems, and CRF cannot recover precise heterogeneity from a small aggregate panel with coarse treatment support. The growth treatment is too closely related to common annual policy movements to serve as a reliable main exposure measure.

Future research should prioritize district-year wage-region mappings, employment-weighted provincial exposure, a longer panel, and worker-level VHLSS or Labor Force Survey microdata. A stronger design would exploit a credible policy threshold, unexpected reform, border comparison, or other source of plausibly exogenous exposure.

## 9. Conclusion

This study provides recent province-year evidence on regional minimum wage exposure and informal employment in Vietnam. Its central result is not a single preferred coefficient but a structured divide: specifications relying on between-province differences estimate negative associations, while conventional within-province panel specifications estimate positive associations. Flexible estimators reproduce rather than resolve this divide. Main DML estimates are negative and relatively stable, but they weaken sharply when province indicators are introduced; CRF estimates are also negative in direction but statistically uncertain.

The evidence is therefore specification-sensitive and, more fundamentally, variation-source-sensitive. It shows that regional minimum wage exposure is related to informal employment in the available data, but it does not establish whether higher minimum wages causally increase or decrease informality. The contribution is to document this limitation transparently and identify the data and research design needed to move from conditional association to credible causal inference.

## References

Card, D., and A. B. Krueger. 1994. “Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania.” *American Economic Review* 84(4): 772–793.

Cengiz, D., A. Dube, A. Lindner, and B. Zipperer. 2019. “The Effect of Minimum Wages on Low-Wage Jobs.” *Quarterly Journal of Economics* 134(3): 1405–1454.

Chernozhukov, V., D. Chetverikov, M. Demirer, E. Duflo, C. Hansen, W. Newey, and J. Robins. 2018. “Double/Debiased Machine Learning for Treatment and Structural Parameters.” *The Econometrics Journal* 21(1): C1–C68.

Comola, M., and L. de Mello. 2009. “How Does Decentralized Minimum-Wage Setting Affect Employment and Informality? The Case of Indonesia.” OECD Economics Department Working Paper.

Del Carpio, X., H. Nguyen, P. Nguyen, and H. Wang. “The Impact of Minimum Wages on Employment, Wages and Welfare: The Case of Vietnam.” Working-paper version. **Publication year and final bibliographic details require verification before submission.**

Nguyen Viet Cuong. “The Impact of Minimum Wages on Employment: Evidence from a Lower Middle-Income Country.” GLO discussion-paper and journal versions. **Final journal year, volume, issue, and page details require verification before submission.**

Pérez Pérez, J. 2020. “The Minimum Wage in Formal and Informal Sectors: Evidence from an Inflation Shock.” *World Development* 133: 104999.

## Data and reproducibility note

All numerical results in this draft are drawn from the repository's validated analysis panel and generated result tables. The numbered pipeline scripts reproduce data processing, diagnostics, baseline models, DML analyses, and CRF outputs. Before external submission, the official source citation and definition for `informal_rate`, the district-level legal basis for wage-region assignments, and bibliographic details explicitly marked above must be verified.
