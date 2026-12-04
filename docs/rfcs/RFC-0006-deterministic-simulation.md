# RFC-0006 — Deterministic simulation

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-SIM-01, PHO-SIM-02, PHO-SIM-03, PHO-SIM-04, PHO-SIM-05.

## Modes and scheduler

Historical replay exposes observed market states to hypothetical orders. Interactive synthetic
markets let participants alter an exchange's state. Hybrid runs declare the boundary between
observed and generated state. Every result records mode; no hybrid result may be labeled historical.

A virtual clock advances to the next scheduled event. The deterministic key includes virtual time,
phase, source identity and per-source ordinal. The phase ordering of market updates, decisions,
order arrivals and acknowledgments is versioned. Events cannot be inserted into the past.
Compression changes wall time only. Bound queues and workloads; exceeding a bound produces a typed
failure rather than dropping an event invisibly.

Assign PRNG substreams by stable universe/participant/purpose identities, not thread assignment.
Pin generator, version, draw transformations and stream derivation. Checkpoints preserve full RNG
and scheduler state. Batch parallelism returns results in a fixed order and reduces them with the
qualified tree. Parallel execution cannot change a universe's economic rules.

## Participants and exchange

Candidate participants: noise, momentum, FOMO, loss-averse, leveraged, market maker, arbitrageur,
fundamental investor, constrained institution and contrarian liquidity provider. Each has versioned
observations, objective, action policy, constraints, latency and capital. These are mechanisms for
controlled experiments, not validated replicas of human psychology.

Exchange rules include tick/lot precision, matching, fees, cancellation, funding, margin, liquidation,
position accounting, circuit/disruption behavior and partial fills. Initial implementation starts
with the smallest venue-independent synthetic rule set that can support canaries. Venue-specific
historical claims require qualified venue semantics. Ledger conservation is per asset with explicit
external flows; mark-to-market changes are not cash transfers.

## Canaries and limits

U001 establishes a null without incremental behavioral information, U012 makes apparent gross alpha
disappear after costs, and a separate positive canary has a deliberately planted predictive link.
The positive canary's effect and samples must be strong enough under a frozen design to exercise
the detector. Null testing estimates a false-positive rate across seeds with confidence bounds;
individual false positives at a nominal alpha do not by themselves prove a broken test.

Record exposure counters: gap encountered, recovery reached, margin breached, partial fill,
future revision rejected, holdout revisit rejected, and the relevant canary active. A test that
never reaches its hazard cannot establish hazard handling. Synthetic controls establish sensitivity
and false-positive behavior under the generator, not real-world profitability.

## Acceptance

Replay identical seeds and checkpoints, vary thread schedules, mutate delayed events, inject order
and ledger faults, and require exact named invariant failures. Full universes are M5 work;
this package contains a registry and small temporal/lifecycle reference checks only.
