# Open questions and freeze blockers

Status: draft. Owners below are accountable roles; no people have been assigned. A pending decision
is not permission for an agent to infer favorable values after seeing results.

| ID | Decision | Owner | Blocks | Safe behavior while open |
|---|---|---|---|---|
| OQ-01 | Exact venues, instruments, period and data budget | Data / owner | M2 acquisition and EXP-001 freeze | Qualify samples; purchase nothing |
| OQ-02 | Provider terms, retention and redistribution eligibility | Data / owner | Dataset use and publication | Preserve eligibility as unknown |
| OQ-03 | Rust toolchain, target, SIMD, FMA and numerical backend | Numerics | M1 qualification | No bitwise portability claim |
| OQ-04 | Per-primitive sample minima and error budgets | Numerics / reviewer | G1 | Dossier remains unqualified |
| OQ-05 | Capitulation trigger, reversal target, sampling and feature windows | Research | EXP-001 freeze | Draft definitions only |
| OQ-06 | Episode definition, splits, embargo, test family, power and minimum effect | Research / reviewer | G4 and holdout authorization | No confirmatory run |
| OQ-07 | Entry/exit, notional, fee tier, fill rules, latency and adverse costs | Execution / reviewer | G6 and EXP-001 freeze | Abstain from executable EV |
| OQ-08 | Calibration, tail-risk, drawdown, capacity and economic thresholds | Research / execution | Promotion | No threshold inferred from results |
| OQ-09 | Named independent verifier and replication scope | Owner | G5 and M0 approval | Roles remain unassigned |
| OQ-10 | Artifact format limits, canonical hashing and crash-durability profile | Data / numerics | M2 write contracts | Draft schemas do not imply interoperability |
| OQ-11 | License and dependency qualification policy | Owner | Distribution and dependency approval | No license assigned |
| OQ-12 | Prospective duration, stopping and degradation policy | Research / owner | G8 | No paper-trading claims |

Closing an item records rationale, evidence, date and reviewer. A changed normative meaning also
requires an ADR and specification revision. Holdout access still needs explicit human authorization
bound to the actual frozen protocol; reviewing this spec does not grant it.
