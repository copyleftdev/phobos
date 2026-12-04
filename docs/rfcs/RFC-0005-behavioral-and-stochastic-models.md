# RFC-0005 — Behavioral and stochastic models

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-MOD-01, PHO-MOD-02, PHO-MOD-03, PHO-MOD-04.

## Exponential Hawkes specification

For event types i,j and event times t_k^j strictly before t:

`lambda_i(t) = mu_i + sum_j sum_(t_k^j < t) alpha_ij exp(-beta_ij (t-t_k^j))`.

Time unit is pinned. Mu and alpha have units events/time; beta has units 1/time; the integrated
branching matrix `K_ij = alpha_ij / beta_ij` is dimensionless. For a stationary linear unmarked
model require mu >= 0, alpha >= 0, beta > 0 and spectral radius rho(K) < 1 with a frozen numerical
margin accounting for eigenvalue error. Near criticality is a risk/uncertainty diagnostic.

A marked extension multiplies each excitation by nonnegative `g_ij(mark)`. Its specification pins
mark units, missingness, normalization and distribution assumptions. With the appropriate
exogenous-mark assumptions the integrated expectation includes `E[g_ij(M_j)]`; do not apply the
unmarked stationarity matrix unchanged. Endogenous/dependent mark designs need their own stability
argument and qualification. Candidate event types include buys, sells, long/short liquidations,
withdrawal, replenishment and volatility shocks; avoid double-counting derived events without a model.

## Likelihood and estimation

For window [0,T], log likelihood is the sum of log event intensities minus integrated intensity,
with explicitly modeled pre-window history. An event contributes according to left-limit intensity;
it cannot excite itself at its timestamp. Tie policy reflects timestamp resolution; artificial
within-tick ordering is not treated as known event order. Missing feed intervals require a qualified
observation model or exclusion; a partial feed is not a complete point process.

Use analytic kernel integrals and stable exponential differences where appropriate. Enforce parameter
constraints, record initialization and optimizer diagnostics, and report boundary solutions,
identifiability and parameter uncertainty. Residual/time-rescaling tests and comparison to independent
or externally driven intensity models are required. A good in-sample likelihood is insufficient.

## Other model families

OU, jump diffusion, compound Poisson, state-space and first-passage models need the same dossier.
AR/GARCH/EGARCH, VAR, cointegration, error correction, Kalman, quantile regression and local
projections require explicit stationarity, innovation, sampling and identification assumptions.
HMM/HSMM, Bayesian change-point, CUSUM and sequential likelihood need filtering and stopping rules.
EVT/GPD, expected shortfall, tail dependence and rare-event importance sampling require threshold,
weight, convergence and tail-estimation diagnostics. Pearson, Spearman, lagged correlation,
conditional regression or mutual information are admitted only for a named hypothesis.

## Acceptance

Check analytic one-type cases, zero-excitation Poisson behavior, likelihood integrals, unit changes,
unstable branching matrices, unobserved history and time-rescaling diagnostics. Replicate a model
with an independent implementation before interpreting its empirical advantage.
