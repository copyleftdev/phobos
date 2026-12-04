# Qualification and evaluation policy

S gates check this specification. G gates qualify a specific primitive/model/dataset/experiment
revision. Neither class implies owner approval. Every gate decision records scope, immutable
artifacts, checker version, independent reviewer when required, status and limitations.

## Specification checks shipped in v0.1.0

| Gate | Executed check | Limit |
|---|---|---|
| S1 | JSON schemas and explicit positive/negative fixtures | Shapes, not full runtime meaning |
| S2 | PRD requirement bodies equal registry; IDs, owners, RFCs, milestones and gates resolve | Traceability, not implementation compliance |
| S3 | Local Markdown file links resolve | No external URL or literature verification |
| S4 | Reference availability and bounded lifecycle scenarios pass with exposure | Small deterministic Python contract, not Rust or market simulation |
| S5 | Deliberate document/schema/fixture mutations fail at the expected gate | Spec checker sensitivity only |
| S6 | Deliberate temporal and holdout-policy faults are detected by reference cases | Finite examples/state exploration, not formal proof |

`make quick` runs S1–S3. `make check` also runs S4–S6. No TLC execution is claimed.
A future formal-model milestone should model experiment freeze/authorization and data-gap recovery,
with honest invariant configurations, deliberate bug configurations and reachability witnesses.
Safety checking in a finite model does not prove the future implementation or liveness without assumptions.

## Research promotion gates

| Gate | Required evidence | First milestone |
|---|---|---|
| G0: Formal specification | Definition, domain, assumptions, error budgets and frozen applicable protocol | M0/M1 |
| G1: Independent oracle agreement | Independent reference and agreed numerical error evidence | M1 |
| G2: Properties and mutation checks | Adversarial properties, relevant killed faults and exposure witnesses | M1/M4/M5 |
| G3: Provenance and temporal integrity | Immutable lineage, qualified books and future-mutation immunity | M2 |
| G4: Out-of-sample predictive improvement | Frozen endpoints, chronological comparisons and corrected inference | M6 |
| G5: Robustness and replication | Independent periods/regimes plus declared independent replication | M6 |
| G6: Positive executable net expectancy | Frozen base/adverse costs, positive primary lower confidence bound and risk limits | M7 |
| G7: Replay/live feature consistency | Same causal feature contract over qualified live capture and replay | M8 |
| G8: Prospective paper evidence | Frozen prospective evaluation, calibration/economics and independent review | M8 |

All registry G statuses start not_run. Passed prerequisites must refer to the exact versions used;
a changed model, dataset or policy may invalidate downstream evidence. Not every primitive needs
G4–G8, but every tradability claim needs its applicable full chain. Waivers cannot erase leakage,
unexplained numerical failure, unqualified costs or missing required evidence.

## Provisional scientific acceptance

No unresolved leakage or unexplained numerical errors; deterministic replay qualified; error budgets
met; corrected significance threshold provisionally 0.05; positive lower confidence bound on primary
economic endpoint; frozen calibration improvement criterion; positive base/adverse expectancy;
robustness and independent replication. Finalize thresholds, effect sizes, power, test families,
confidence methods and risk limits before testing. Pending thresholds block freeze.

A p-value alone cannot pass G6. A ledger profit alone cannot pass G4. A synthetic canary cannot
pass empirical or prospective gates. A failed null test does not establish absence of all opportunity.

## Tool and evidence program

Use property, differential, metamorphic, mutation, stateful model-based, fuzz, deterministic
simulation, high-precision, concurrency and statistical coverage checks where applicable. Planned
Rust tools: proptest, cargo-mutants, cargo-fuzz, loom, criterion, cargo-nextest, cargo-deny and Miri.
Record exposure and surviving mutations. Test budgets, timeouts and skipped checks must be reported;
a missing tool does not turn not-run into passed evidence.
