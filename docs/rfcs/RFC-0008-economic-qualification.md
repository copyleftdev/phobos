# RFC-0008 — Economic qualification

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-ECO-01, PHO-ECO-02, PHO-ECO-03, PHO-ECO-04, PHO-ECO-05.

## Economic endpoint

`EV_net = E[gross return] - E[execution costs] - E[financing costs]` is a decomposition whose
terms must use compatible units, horizon and capital convention. Prefer a cash-flow ledger whose
fills, fees, funding and settlements can be independently reconciled. If entry/exit prices already
include spread and slippage, do not subtract them again as extra costs.

The policy pins side, decision trigger, notional, order kind, price limits, arrival latency,
queue assumptions, partial fills, cancellation, expiry, exit, failures, funding timestamps,
borrow and collateral/margin rules. A failed entry is not a winning zero-cost filled trade;
report attempts, fills and deployed-capital returns separately. No-fill selection bias and censored
positions require explicit treatment.

## Execution evidence

Model spread, fees, slippage, impact, latency, adverse selection, financing, margin and execution
failure. State which components are already embedded in fill prices. Unknown queue position is an
uncertainty scenario, not an observed fact. Historical L2 alone does not identify every hypothetical
fill or endogenous impact. If an essential component lacks a defensible estimate, executable EV
is unavailable even if forecast quality is measurable.

Predefine base and adverse scenarios, stress cost increments, fill reductions, delayed reaction,
missing liquidations, persistent trends and disruptions. Capacity measures marginal deterioration
with size and participation; it cannot be inferred from one tiny hypothetical trade.

## Acceptance and ongoing evidence

Freeze a minimum economic effect, confidence procedure, tail loss, expected shortfall, drawdown,
capital utilization, turnover, autocorrelation, concentration and capacity limits. Require a positive
lower confidence bound on the primary endpoint and positive expectancy under base and adverse
assumptions. Exact statistical treatment of adverse scenarios is part of freeze; it cannot be
chosen after favorable sensitivity results.

Risk-adjusted baselines distinguish anomalies from compensation for undesirable risk. Replay/live
feature parity is G7; frozen prospective paper evaluation is G8. Paper performance still omits
some actual execution risks and is not live deployment approval. Define alpha-decay monitoring,
calibration drift, covariate/OOD shifts and execution degradation with frozen stopping and review rules.

## Acceptance tests

Reconcile a hand-computed fill ledger, invert one fee sign to trigger a failure, reject an impossible
fill, simulate no fills and residual inventory, and exercise U012 where gross attractiveness vanishes
after costs. No net-profit qualification is claimed until empirical execution evidence is adequate.
