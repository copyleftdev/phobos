# EXP-001 — Conditional reversal following leveraged capitulation

Version: 0.1.0 · Status: **draft / not frozen / not authorized / not run**  
Primary hypothesis: H001 revision 1 · Related: H004, H009, H010  
Protocol owner: research role, unassigned · Independent reviewer: unassigned

## 1. Question and estimands

Does liquidation intensity, directional flow and liquidity replenishment improve reversal
forecasts for BTC and ETH beyond volatility, price and volume baselines? Does that improvement
survive an executable policy and adverse costs? The second question cannot be answered merely by
winning the first.

For decision t, define eligible feature vector X_t and binary reversal target Y_(t,h) under a
frozen label rule. Primary horizon h=5 minutes. Secondary h=1 and 15 minutes belong to the
predeclared multiplicity family. Proposed primary predictive contrast:

`Delta_loss = mean[L(p_baseline,Y) - L(p_candidate,Y)]` on paired eligible out-of-sample decisions.

Positive is improvement. Proposed proper loss is Bernoulli log loss; treatment of exact 0/1
predictions and any numerical probability floor must be frozen and reported, not silently clipped.
Brier score and calibration curves are diagnostic candidates. Their role in promotion needs freeze.
The primary economic estimand is expected executable net return per frozen policy opportunity,
with a declared capital denominator and explicit no-fill/failed-order treatment.

## 2. Labels and eligibility — decisions still required

“Capitulation” and “reversal” are not sufficiently precise labels. Before freeze fill in:

| Parameter | Required specification | State |
|---|---|---|
| Trigger | Selling/positioning thresholds and lookback, fit population, confirmation delay | OQ-05 |
| Reversal target | Price convention, direction, threshold, endpoints, censoring and missing quotes | OQ-05 |
| Opportunity clock | Event-triggered or sampled; overlapping triggers; cooldown | OQ-05 |
| Episode | Deterministic boundary and separation rule, known without future labels | OQ-06 |
| Availability | Maximum quote/channel age, timestamp uncertainty and approximation eligibility | OQ-01/05 |
| Data exclusions | Listings, outages, instrument migrations, corrupt books, missing channels | OQ-01/06 |

A proposed starting label is a positive forward midpoint return after an eligible negative shock,
with minimum magnitude frozen before testing. This is **not adopted**: midpoint reversals may not
be executable, and label threshold, endpoints and shock definition remain unresolved. Use the
same target for every model, and a separate explicit fill ledger for the economic endpoint.

## 3. Data and features

BTC and ETH spot/perpetuals, at least two comparable venues with qualified semantics. Exact
venues, dates, feeds and immutable dataset IDs are pending sample qualification. Prefer representative
windows before buying long archives. Include ordinary controls and persistent downtrends; historic
events do not by themselves establish independent episodes.

Candidate features: standardized signed liquidation notional, order-flow imbalance, price
displacement, funding, open-interest change, spread expansion, bid recovery and realized volatility.
Each feature requires units, sign, window, lag, source availability, missingness and fitted-state
identity. Liquidation coverage is incomplete unless independently established; absence of reports
is not automatically zero forced selling. Cross-market and catalyst features require separate
amendments if they expand the search beyond the frozen candidate.

## 4. Comparators and candidate

B0: historical reversal frequency. B1: volatility-conditioned frequency. B2: standardized mean
reversion. B3: price/volume logistic regression. Candidate: regularized probabilistic classifier
using the full feature set; proposed first implementation is regularized logistic regression.
Penalty family, tuning grid, solver, convergence and calibration are unresolved freeze fields.
Choose the primary baseline contrast before final access. Reporting only the weakest baseline is
not acceptable; retain all comparator results and qualification status.

## 5. Partitions, selection and inference

Declare chronological training, tuning, walk-forward validation and untouched final holdout dates.
Purging removes overlapping label intervals; embargo duration and any rolling training schedule
must be justified before freeze. Fit preprocessing, feature selection and calibration inside
training folds. Log all attempted configurations, including failures and manual choices.

The provisional familywise significance level is 0.05. Finalize a correction over claimed models,
horizons, assets, venues and other selections. Propose paired dependence-aware block bootstrap for
loss and net-return uncertainty; block definition, resamples, random streams and interval method
require power/coverage validation. Pin DSR/PBO applicability rather than applying them mechanically.

Freeze minimum meaningful loss improvement, economic effect, target power, independent-information
unit and sample requirement. If independent episodes are insufficient, the result is inconclusive.
Do not treat overlapping labels or two venues reacting to one event as independent episodes.

## 6. Negative and positive controls

Shifted placebo features use a frozen shift rule that cannot inadvertently introduce a legitimate
predictive lag. Block-randomized alignment retains a documented dependence structure. Include
synthetic U001 null runs, known nonpredictive seeds, feature ablations and a planted positive-edge
canary for detector sensitivity. Controls need their own expected outcomes and exposure counts;
selecting only convenient seeds invalidates the demonstration.

Stress cases: increased costs, reduced fills, latency, missing liquidation reports, persistent
downtrend, fundamental collapse and exchange disruption. Retain the unfavorable subgroup results.

## 7. Execution and economic endpoint

Freeze instrument/side, notional, venue, order type, entry delay, limits, partial fills, queues,
cancellation, exit rule, funding/borrow, margin, fees and residual-position handling. Pin base and
adverse scenarios independently of observed net profitability. Reconcile every result from a
ledger; do not charge spread twice. Report conditional filled returns, unconditional per-opportunity
returns and coverage so a favorable fill subset cannot disguise poor executability.

## 8. Decision rule

Supported within tested scope requires qualified mathematics/data, no unresolved leakage,
corrected primary predictive improvement, frozen calibration acceptance, robustness/replication,
and the primary economic lower confidence bound >0 with positive expectancy under frozen base
and adverse scenarios and satisfied tail/capacity limits. Exact margins and scenario inference
are pending OQ-06–08; there is currently **no executable acceptance policy**.

Unsupported: an adequately executed protocol fails its stated acceptance conditions; distinguish
predictive, economic and robustness failure. Inconclusive: input quality, power, identification,
execution estimates or qualification are insufficient. A negative result does not prove all
behavioral opportunities absent. A positive synthetic result does not support market profitability.

## 9. Required output bundle

Protocol/authorization identities; manifest; dataset and completeness reports; all configuration
attempts; split and overlap audit; paired predictions and losses; forecast calibration and coverage;
fill/ledger records; economic uncertainty and sensitivity; subgroup results; control outcomes;
failures; replication dossier; reviewer disposition; exact reproduction instructions.

## 10. Freeze checklist

All OQ-01–10 items relevant to this experiment resolved; label/feature/solver definitions complete;
qualified data and primitives; power analysis completed without final holdout; all endpoints,
thresholds and stopping rules explicit; independently reviewed protocol hash; human holdout
authorization bound to that hash. This draft satisfies none of those by implication.
