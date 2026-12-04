# RFC-0007 — Experimental validity

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-EXP-01, PHO-EXP-02, PHO-EXP-03, PHO-EXP-04, PHO-EXP-05, PHO-EXP-06, PHO-EXP-07.

## Registration and freeze

A protocol identifies hypothesis revision, dataset and eligibility, target/labels, horizon, candidate,
baselines, fitted-state rules, search space, every attempted configuration, endpoints, cost policy,
statistical/economic acceptance and stopping rules. Draft exploration is labeled exploratory.
Freeze means all material values are filled and the exact artifact has an immutable digest reviewed
before final evaluation. A file called PROTOCOL.md is not frozen by virtue of its name.

Chronological development partitions precede an untouched final holdout. Purge training labels
whose outcome intervals overlap validation/test intervals. Define embargo from label horizons,
serial dependence and data availability, with leakage tests at interval boundaries. Training-only
feature selection, calibration and hyperparameter search are nested inside this structure.
Overlapping five-minute labels do not create independent five-minute experiments.

## Inference

Use dependence-aware block/stationary bootstrap or another justified uncertainty method with frozen
block selection. Declare family of claims, primary contrast, secondary horizons and configuration
search. Correct multiplicity (method finalized before freeze); assess DSR and PBO only when their
assumptions and sampling design apply, with reasons if inapplicable. Neither statistic replaces
chronological validation. A nominal corrected threshold of 0.05 is provisional, not an adopted result.

Report effect and confidence interval alongside significance. Specify a minimum meaningful effect,
power target, unit of independent information and planned sample size. Add placebo time shifts,
block alignment randomization, feature ablations, common-factor controls and independent venue,
instrument and period validation. Freeze how missingness and failed fits affect the analysis.

## Protected evaluation state machine

`draft -> frozen -> authorized -> evaluated -> retired`.
Freeze binds protocol hash. Authorization is a human-issued record bound to that hash and the
holdout ID. One authorized evaluation transaction computes all preregistered endpoints; an interrupted
transaction remains an access and is retained. Any further access retires confirmatory use of that
holdout, including tuning motivated by previously observed results. A new experiment ID alone does
not make an exposed holdout independent again.

A protocol change after freeze requires a new ID and lineage. Agents cannot issue authorization
records or edit acceptance policy to convert failure to success. Independent review records data,
implementation, analyst and environment independence; rerunning the same code is reproducibility,
not an independent implementation.

## Conclusions

Failure to reject H0 does not establish H0. An adequately powered equivalence or noninferiority
question requires its own frozen margin and test. Data, power or identification shortfalls yield
inconclusive results. Retain all attempts, rejected models, diagnostic failures and adverse outcomes.
