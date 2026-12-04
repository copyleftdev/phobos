# RFC-0004 — Features and forecasting

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-FOR-01, PHO-FOR-02, PHO-FOR-03, PHO-FOR-04, PHO-FOR-05, PHO-FOR-06.

## Feature definition

Each feature declares instrument, venue, value units, orientation, sampling, event/availability
window, minimum observations, stale limit, missingness, transform, fitting population, lineage
and numerical qualification. Fit scalers, imputers, clipping rules and weights only inside eligible
training folds. Freeze them for evaluation unless the protocol explicitly defines causal updates.
Ablations and baselines use comparable availability and selection rules; report coverage shifts.

The baseline is `B(t) = sum_i w_i z_i(t)`. Positive means candidate buying pressure; negative means
distressed selling pressure. Feature sign alignment is declared before fitting. Missing features
never become zero or silently cause weight renormalization; a separately qualified missing-input
model may be selected with an explicit identity.

Robust normalization is `(x - trailing_median)/(1.4826 * trailing_MAD)` with the exact median,
window and degeneracy convention in the normalization dossier. The scaling constant is a fixed
convention associated with normal calibration; it does not guarantee unit variance under heavy tails.

## Forecast contract

A target is a fully specified event or random variable, not the word “reversal.” A forecast records
instrument/venue, decision time, horizon, target specification, probability or predictive
distribution, uncertainty method and interval, regime posterior, freshness, validity/evidence,
OOD diagnostics and abstention. Probabilities are finite and inside [0,1]; a regime vector sums
to one within a declared budget. Never replace invalid values by clipping without a qualified rule.

Candidate horizons are 1s, 10s, 1m, 5m, 15m, 1h and 1d. Enable each only when latency, resolution,
labels and execution assumptions support it. Baselines are conditional frequency, random walk,
logistic regression, autoregression, volatility-adjusted momentum and mean reversion.

Advanced models include Bayesian hierarchy, HMM, Hawkes, state space, quantile regression,
survival, gradient boosting and calibrated ensembles. Training, probability calibration and model
selection all remain inside the training/validation structure. A model does not pass by predicting
less often without coverage and abstention accounting.

## Behavioral states

Estimate `P(S(t) | X(1:t))`, where X includes flow, liquidity, leverage, volatility, displacement,
supplemental sentiment and catalysts. Candidate labels: neutral, accumulation, exuberance,
overcrowding, panic, capitulation, recovery and fundamental repricing. Online filtering is eligible;
full-series smoothing is not eligible for a historical decision. State naming/permutation and
state-count selection are fitted without holdout inspection. Compare against observable-state models.

## Acceptance

Test normalization against hand-derived examples; mutate future features and fit state; verify
forecast simplex and uncertainty invariants; compare proper loss and calibration on paired eligible
samples. Numerical validity, predictive qualification and economic qualification remain distinct flags.
