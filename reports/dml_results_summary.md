# DML Results Summary

## 1. Purpose

DML is used as a flexible-control robustness exercise after the baseline OLS, fixed-effects, and two-way fixed-effects (TWFE) models. Its purpose is to assess whether theta remains stable when the nuisance functions are estimated flexibly, not to establish a causal effect.

## 2. Specification

- Outcome: `informal_rate`.
- Treatments: `real_min_wage`, `log_real_min_wage`, `min_wage_growth`.
- Controls W: `unemployment_rate`, `labour_productivity`, `trained_labour_rate`, `log_employed_persons` plus year dummies.
- Province dummies are not included in the main DML because the sample is small.
- Cross-fitting: 5 folds with seeds 42, 123, 2024.
- Learners: `ridge_numpy`, `random_forest_custom`, `gradient_boosting_custom`.
- Standard errors: clustered by province when available; fallback is reported if used.

## 3. Main Findings

- `real_min_wage`: theta_mean = `-1.014e-05`, theta_std = `3.921e-06`, share_positive = `0.00`, share_ci_contains_zero = `0.33`. Theta is relatively stable across learners/seeds, but remains a robustness check, not causal proof.
- `log_real_min_wage`: theta_mean = `-33.3366`, theta_std = `12.3548`, share_positive = `0.00`, share_ci_contains_zero = `0.22`. Theta is relatively stable across learners/seeds, but remains a robustness check, not causal proof.
- `min_wage_growth`: theta_mean = `-67.9913`, theta_std = `59.4457`, share_positive = `0.11`, share_ci_contains_zero = `1.00`. Theta changes sign across learners/seeds; treat as unstable exploratory evidence.

## 4. Comparison With the Baseline TWFE Model

- `real_min_wage`: DML theta_mean = `-1.014e-05`, while the TWFE coefficient is `3.688e-06`; the estimates have opposite signs. The TWFE p-value is `0.0481`.
- `log_real_min_wage`: DML theta_mean = `-33.3366`, while the TWFE coefficient is `13.3251`; the estimates have opposite signs. The TWFE p-value is `0.0375`.
- `min_wage_growth`: DML theta_mean = `-67.9913`, while the TWFE coefficient is `-18.1496`; the estimates have the same sign. The TWFE p-value is `0.7656`.

This comparison is diagnostic rather than definitive because the main DML specification flexibly controls for W and year indicators but does not include province indicators in the nuisance functions. TWFE remains the main conventional panel-data benchmark.

## 5. Cautious Interpretation

Some theta estimates are unstable in sign or magnitude across learners and seeds. The current data therefore do not provide sufficiently strong evidence for a definitive conclusion based on DML.
Some confidence intervals include zero, so the statistical evidence is not consistent across DML specifications.

DML provides an additional assessment of theta stability after flexibly controlling for nonlinear nuisance relationships. The results require cautious interpretation because identification remains limited, the data are aggregated at the province-year level, and wage-region exposure is approximated at the province level.

These results should not be interpreted as evidence that DML establishes a causal effect of minimum wages on informal employment.

## 6. Output Files

- `reports/tables/dml_main_results.csv`
- `reports/tables/dml_theta_by_fold.csv`
- `reports/tables/dml_theta_by_seed.csv`
- `reports/tables/dml_theta_by_learner.csv`
- `reports/tables/dml_theta_stability.csv`
- `reports/figures/dml/dml_theta_by_learner.png`
- `reports/figures/dml/dml_theta_by_seed.png`
- `reports/figures/dml/dml_theta_by_fold.png`
