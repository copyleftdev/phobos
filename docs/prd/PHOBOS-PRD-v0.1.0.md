# PHOBOS — Hypothesis-Driven Research PRD

Version: 0.1.0 · Status: M0 draft · Date: 2026-12-04  
Classification: experimental quantitative research · Implementation language: Rust

> Measure irrationality. Model its consequences. Disprove the opportunity before risking capital.

## 1. Problem and thesis

Markets combine uncertainty, leverage, liquidity constraints, institutional obligations,
asymmetric information and behavioral responses. A dramatic move may be an emotional overreaction,
a rational repricing, forced selling, persistent momentum, temporary liquidity dislocation,
ordinary variation or compensation for bearing risk. Price extremity alone does not identify an opportunity.

PHOBOS investigates whether **observable behavioral and mechanical pressures can produce
statistically defensible, temporally valid and economically executable forecasts**. Fear and greed
are latent constructs. Revealed behavior takes priority over declared sentiment; labels describe
models, not a direct measurement of participants' mental states.

The primary hypothesis is that, in identifiable regimes, pressure, positioning, liquidity depletion
and displacement change conditional future-return distributions relative to risk-adjusted baselines,
and that some differences survive execution costs and tail risk.

**H0:** no reproducible incremental economic advantage remains after controlling for existing
risk factors, selection bias, temporal leakage and execution costs. Failure to reject H0 is acceptable.
A statistically significant forecast is not yet an executable opportunity.

## 2. Users and research journey

The researcher specifies a falsifiable claim; the numerical engineer qualifies its primitives;
the data engineer reconstructs what was knowable; the experimenter freezes and runs comparisons;
an independent reviewer examines evidence and counterexamples. These are roles, not staffed teams.
The owner authorizes protected holdout access and reviews protocol changes.

A complete research run moves from registered hypothesis through qualified inputs, a frozen protocol,
reproducible execution, uncertainty and cost analysis, to a bounded conclusion. Any step can return
blocked, failed or inconclusive evidence without erasing the work.

## 3. Scope and non-goals

Initial instruments are BTC and ETH spot and perpetuals across at least two documented comparable
venues, subject to data eligibility. Future extensions include equities, options, futures and
prediction markets. There is no promise that every asset, venue or forecast horizon is supportable.

The library provides robust statistics, pressure features, market microstructure, positioning,
stochastic and latent-state models, probabilistic forecasts, extremes, historical reconstruction,
deterministic simulation, experimental inference, economic qualification and degradation monitoring.

Out of scope: live trading, portfolio management, guaranteed profit, a generic agent framework,
broker-shaped core abstractions, social sentiment as the primary signal, a universal dependence
framework, BRAVAIS and unstable internal experimental mathematical dependencies. Mature third-party
Rust crates remain candidates subject to qualification; “no external experimental dependencies”
does not mean “no third-party libraries.”

## 4. Product principles

1. Preserve the distinction between a number, a valid estimate and a qualified conclusion.
2. Use only information actually available at a decision, including fitted state and revised metadata.
3. Require simple baselines to lose fairly before adding model complexity.
4. Freeze consequential choices before seeing confirmatory results.
5. Test that checks can fail; record whether the dangerous situation occurred.
6. Make every claim reconstructible from immutable artifacts.
7. Treat abstention, rejection and insufficient evidence as useful outputs.

## 5. Authority and normative language

MUST and MUST NOT define obligations. SHOULD denotes an explicit recommendation whose departure
requires a rationale. MAY denotes an option. Requirements below have permanent `PHO-*` IDs and
verbatim entries in `requirements/phobos.json`. The PRD owns their normative wording; RFCs refine
the contracts; schemas define draft serialization; protocols bind experiment-specific choices.
A conflict blocks the affected gate until resolved. A fixture or implementation cannot silently
weaken an obligation. Meaning changes need a version change, ADR and historical record.

The supplied HR-PRD is the source brief. This version organizes it into a specification package;
it does not claim user approval of newly proposed defaults, technical qualification or experiment freeze.

## 6. Normative requirements

### Constitution

**PHO-GOV-01** — PHOBOS MUST remain a library-first, deterministic, local-first Rust research product; live order submission and autonomous trading are outside this program.

**PHO-GOV-02** — PHOBOS MUST NOT import, vendor, require or recreate BRAVAIS; dependence estimators require a named hypothesis and a minimal scoped specification.

**PHO-GOV-03** — Every hypothesis MUST have a permanent ID, formal claim, null, protocol, falsification criteria and append-only revision history.

**PHO-GOV-04** — Every attempted experiment, including failed, aborted and inconclusive runs, MUST retain its inputs, outcome and supersession history.

**PHO-GOV-05** — Agents MUST NOT authorize holdout access, alter frozen acceptance rules, suppress failures, relax tolerances to pass or promote an unqualified model.

**PHO-GOV-06** — Research conclusions MUST distinguish exploitable anomaly, non-exploitable anomaly, factor explanation, artifact and insufficient evidence, and MUST state the scope of supporting evidence.


### Mathematical qualification

**PHO-NUM-01** — Every mathematical primitive MUST have the qualification dossier defined in specs/mathematics/DOSSIER.md before promotion.

**PHO-NUM-02** — Every qualified primitive MUST meet frozen absolute, relative and ULP budgets appropriate to its domain and conditioning against an independently implemented oracle.

**PHO-NUM-03** — Numerical APIs MUST return typed invalidity for unsupported, nonfinite, degenerate or failed computations; missing observations MUST NOT become zero.

**PHO-NUM-04** — Exact prices, quantities and ledger amounts MUST use checked fixed-point or decimal arithmetic with explicit units, scales and rounding.

**PHO-NUM-05** — Floating-point reductions, PRNG streams and numerical environments MUST be recorded sufficiently to reproduce the declared determinism level.

**PHO-NUM-06** — A primitive MUST pass adversarial properties, metamorphic checks and relevant fault mutations before qualification; test exposure MUST be recorded.


### Data and time

**PHO-DAT-01** — Raw acquisitions MUST preserve immutable provider bytes, acquisition metadata, licensing eligibility and content hashes; corrections MUST create new artifacts.

**PHO-DAT-02** — Canonical events MUST identify schema, venue, instrument, source record, provenance and known timestamps with explicit missingness and clock uncertainty.

**PHO-DAT-03** — Every feature and fitted artifact MUST be eligible using information available by its decision time; ambiguous availability MUST be conservatively bounded or rejected.

**PHO-DAT-04** — Changing or appending future records MUST NOT alter any earlier decision produced from the same eligible data prefix.

**PHO-DAT-05** — Replay MUST use a recorded deterministic total order consistent with availability and source sequencing, without claiming that tie-breaking proves cross-venue causality.

**PHO-DAT-06** — Order-book reconstruction MUST detect duplicates, sequence gaps and invalid states; a broken book MUST remain ineligible until a documented resynchronization succeeds.

**PHO-DAT-07** — Completeness reports MUST distinguish missing channels, outages, duplicates, revisions and unknown coverage; reported liquidations MUST NOT be represented as exhaustive.

**PHO-DAT-08** — Dataset eligibility MUST be declared separately for research forecasts, latency-sensitive replay and execution estimates.


### Features and forecasts

**PHO-FOR-01** — Feature specifications MUST pin units, sign, window boundaries, availability, missingness, transformations, fitted state and versioned lineage.

**PHO-FOR-02** — The signed pressure baseline MUST use directionally aligned features and training-only weights, with positive values denoting candidate buying pressure.

**PHO-FOR-03** — Robust normalization MUST use a documented trailing median and MAD convention and return typed insufficient-sample or zero-dispersion outcomes.

**PHO-FOR-04** — A forecast MUST identify target, horizon, distribution or probability, uncertainty, freshness, validity, evidence and abstention reasons.

**PHO-FOR-05** — Latent-state outputs MUST include posterior uncertainty and out-of-distribution diagnostics; behavioral labels MUST NOT be treated as proof of participant psychology.

**PHO-FOR-06** — Complex models MUST demonstrate incremental out-of-sample value over frozen simple baselines under the same eligible samples and cost assumptions.


### Stochastic and behavioral models

**PHO-MOD-01** — Hawkes models MUST specify event types, marks, kernel units, observation windows, boundary treatment and stationarity policy before fitting.

**PHO-MOD-02** — Stationary linear exponential Hawkes models MUST enforce nonnegative parameters, positive decay rates and spectral radius of the integrated branching matrix below one.

**PHO-MOD-03** — Model estimation MUST report convergence, constraints, identifiability concerns, residual diagnostics and assumption failures.

**PHO-MOD-04** — Asymmetric, regime, cross-market and dependence claims MUST control their stated baseline factors and availability assumptions.


### Simulation and replay

**PHO-SIM-01** — Simulation MUST distinguish historical replay, interactive synthetic price formation and hybrid results in every artifact.

**PHO-SIM-02** — Virtual-clock compression and parallel scheduling MUST preserve event ordering, eligibility and market rules under a pinned seed and stream-allocation policy.

**PHO-SIM-03** — Synthetic universes MUST version participants, exchange rules and parameters, and MUST include null, known-edge, execution-trap and corruption canaries.

**PHO-SIM-04** — Historical replay MUST NOT claim hypothetical orders changed the recorded market or that unobserved queue positions are known.

**PHO-SIM-05** — Financial simulation MUST conserve per-asset quantities with explicit external flows, charges, settlements and residual positions.


### Experimental validity

**PHO-EXP-01** — Every experiment MUST freeze hypothesis, target, horizons, dataset, feature and model definitions, baselines, search space, split policy, endpoints and acceptance policy before final holdout access.

**PHO-EXP-02** — Temporal evaluation MUST use chronological partitions with declared purging and embargo sufficient for label overlap and information availability.

**PHO-EXP-03** — Inference MUST account for dependent observations, attempted configurations and multiple claims using a preregistered correction and uncertainty procedure.

**PHO-EXP-04** — Final holdout access MUST require a recorded human authorization bound to a frozen protocol; repeated access MUST retire confirmatory use of that holdout.

**PHO-EXP-05** — Experiment reports MUST include effect sizes, uncertainty, calibration, failures, placebos, ablations and cross-period, instrument and venue results where eligible.

**PHO-EXP-06** — Insufficient data quality, independent episodes or power MUST produce an inconclusive outcome rather than acceptance or evidence that the null is true.

**PHO-EXP-07** — Independent replication MUST declare its code, data, analyst and environment independence and conflicts; a rerun alone MUST NOT be called independent replication.


### Economic qualification

**PHO-ECO-01** — Economic evaluation MUST model spread, fees, slippage, impact, latency, fills, queues, adverse selection, financing, margin and execution failures or explicitly disqualify unsupported claims.

**PHO-ECO-02** — Net returns MUST be derived from an explicit executable entry/exit policy and cash-flow convention without double-counting spread, slippage or funding.

**PHO-ECO-03** — Economic promotion MUST satisfy frozen base and adverse assumptions and a positive lower confidence bound on the primary net endpoint, with tail-risk and capacity limits.

**PHO-ECO-04** — Reports MUST separate excess returns from risk compensation and disclose drawdown, expected shortfall, turnover, exposure, capacity and concentration.

**PHO-ECO-05** — Prospective evaluation MUST use a frozen paper model with replay/live feature parity and preregistered drift, degradation and stopping rules.


### Evidence and abstention

**PHO-EVD-01** — Every reproducible run MUST bind immutable code, dependency, environment, dataset, feature, model, parameter, execution, seed, clock, acceptance-policy and output identities.

**PHO-EVD-02** — Gate decisions MUST cite immutable evidence and use explicit pass, fail, blocked or not-run status; missing evidence MUST NOT pass.

**PHO-EVD-03** — The public research API MUST return typed abstention for unavailable, stale, corrupt, unqualified, out-of-distribution, uncertain, numerically failed or economically unsupported inputs.

**PHO-EVD-04** — Published claims MUST distinguish specification checks, bounded model checks, mathematical qualification, synthetic controls, empirical evidence and prospective evidence.

## 7. Research program

The permanent [H001–H010 registry](../../research/hypotheses/REGISTRY.md) keeps claims separate
from their implementations. [EXP-001](../../research/experiments/EXP-001/PROTOCOL.md) tests whether
liquidation intensity, directional flow and replenishment jointly improve conditional reversal
forecasts. It is a draft protocol with explicit freeze blockers, not a completed preregistration.

Candidate mathematical domains include robust estimators and covariance; Gaussian, Student-t,
GPD and mixture probability models; Bayesian updating; OU, jump, Poisson and Hawkes processes;
AR, GARCH/EGARCH, VAR, cointegration, error correction, Kalman, quantile regression and local
projections; HMM/HSMM and change-point detection; microstructure impact and resiliency;
EVT, expected shortfall, first-passage and rare-event simulation. Their inclusion is a research
agenda, not authorization to implement them all in M1.

## 8. Data and architectural shape

The storage layers are immutable raw journal → canonical events → point-in-time features →
experiment artifacts. Provenance and eligibility flow through all layers. The mathematical kernel
cannot depend on connectors, market orchestration or execution adapters. The initial crate layout
is deliberately smaller than the long-term domain map; see RFC-0001.

Data tiers, acquisition candidates, sample qualification and historical episode controls are in
[the data plan](../research/DATA-PLAN.md). No archive purchase is part of this specification task.
Three to five years is an acquisition aspiration, not a sufficient sample-size argument.

## 9. Promotion, delivery and success

[G0–G8](../../plans/EVAL.md) govern research promotion; S1–S6 govern specification checks.
[Milestones M0–M8](../../plans/ROADMAP.md) organize implementation and research. Gates require
inspectable evidence, independent review where specified, and no unresolved leakage or unexplained
numerical failure. The source brief's significance level of 0.05 is provisional and must be
finalized with multiplicity and power before confirmatory access.

The five valuable conclusions are: an anomaly exists and is exploitable within tested conditions;
it exists but is not exploitable; existing factors explain it; it is a statistical artifact;
or evidence is insufficient. Passing a gate does not establish future returns.

Markets do not owe us an opportunity. Mathematics does not owe us a favorable conclusion.
The absence of evidence must never be converted into evidence of alpha.
