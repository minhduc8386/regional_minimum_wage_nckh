# Research Gap

## 1. Prior literature

The minimum wage literature studies employment, wages, working hours, wage distributions, poverty, household welfare, formal employment, informal employment, and self-employment. International studies use OLS, fixed effects, difference-in-differences, event studies, border comparisons, RIF or unconditional quantile regressions, and distributional approaches. Pérez Pérez (2020) is the closest methodological benchmark for this project because it examines formal- and informal-sector responses to an unexpected real minimum wage increase in Colombia.

In Vietnam, Del Carpio et al. study minimum wage effects on employment, wages, self-employment, and welfare using the Vietnam Enterprise Survey and VHLSS for 2006, 2008, and 2010. Nguyen Viet Cuong provides more recent evidence from Labor Force Surveys for 2012–2020, focusing on employment, earnings, and working hours. These studies establish the policy context and relevant labor-market channels, but neither centers the province-year informal employment rate during 2018–2024.

## 2. Data and outcome gap

Many Vietnamese studies use older data or worker- and firm-level microdata that may be difficult to access and replicate. This project instead constructs a balanced panel of all 63 Vietnamese provinces from 2018 to 2024. It combines:

- province-level informal employment rates;
- regional minimum wage policy data;
- CPI adjustment to construct real minimum wage exposure; and
- province-year economic and labor-market controls.

The recent period covers COVID and post-COVID disruptions as well as recent regional minimum wage revisions. The main outcome, `informal_rate`, also differs from the employment, earnings, hours, welfare, informal-contract, and self-employment outcomes emphasized in much of the existing literature.

The project's outcome contribution is therefore narrowly defined: it asks whether regional minimum wage exposure is associated with province-year informal employment rates in Vietnam during 2018–2024, conditional on observed controls and the fixed-effect structure used by each specification. Province-year aggregates cannot identify individual worker transitions and should not be treated as a substitute for microdata.

## 3. Methodological gap

The contribution is not the use of machine learning by itself. It is the transparent sequence used to evaluate the evidence:

1. Define Y, D, and W explicitly.
2. Validate missingness, duplicates, panel balance, and treatment variation.
3. Diagnose nonlinear relationships using raw and residualized LOWESS, predictive comparisons, and formal specification tests.
4. Report OLS, province fixed-effects, year fixed-effects, and TWFE baselines.
5. Evaluate whether a credible DiD or event-study design is feasible before making causal claims.
6. Use DML as a flexible-control robustness exercise and assess stability across learners, seeds, folds, and K choices.
7. Use the province-indicator DML variant to distinguish functional-form sensitivity from differences in the source of variation.
8. Treat Causal Forest DML as exploratory heterogeneity analysis.

This sequence matters because the current diagnostics locate most detectable nonlinearity in the control–outcome nuisance relationship rather than in a simple nonlinear treatment–outcome relationship. Flexible nuisance adjustment is therefore relevant, but it does not supply identification.

## 4. Identification gap

The current data do not support a clean conventional DiD or event-study design:

- treatment is continuous (`log_real_min_wage`, `real_min_wage`, and `min_wage_growth`);
- all provinces are exposed to the regional minimum wage system;
- there is no credible untreated control group;
- the 2018–2024 panel provides limited pre-treatment history for candidate policy changes;
- actual wage regions can vary within provinces at the district level, whereas the current exposure measure uses a province-level approximation; and
- approximately 95 percent of treatment variation is between provinces, leaving limited within-province variation after province heterogeneity is absorbed.

DML and CRF do not create exogenous policy variation or resolve these limitations. Stronger causal identification would require a credible shock or threshold, a cleaner comparison group, district-level policy exposure, a longer pre-period, or worker-level microdata.

## 5. Current contribution and positioning

The project contributes:

- a reproducible Vietnam province-year panel for 2018–2024;
- a direct focus on `informal_rate`;
- CPI-adjusted regional minimum wage measures;
- transparent comparison of between- and within-province estimates;
- formal diagnosis of nonlinear nuisance relationships; and
- DML and CRF robustness diagnostics that explicitly preserve the distinction between flexible adjustment and causal identification.

The safest positioning is:

> This project studies how Vietnam's regional minimum wage exposure is associated with province-year informal employment rates after accounting for observed economic and labor-market factors, fixed-effect structure, and nonlinear nuisance relationships. The estimates are specification-sensitive and variation-source-sensitive. They should be interpreted as conditional associations and robustness diagnostics, not as definitive causal effects.
