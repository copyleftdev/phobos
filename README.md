# PHOBOS

**Behavioral Market Dynamics & Computational Finance**

Measure irrationality. Model its consequences. Disprove the opportunity before risking capital.

PHOBOS is a Rust research library for finding out whether observable market pressure produces
forecasts that survive temporal controls, independent replication, execution costs and tail risk.
A reliable rejection is a successful result. Missing evidence is never evidence of alpha.

This repository contains the **M0 specification**, version **0.1.0**, dated **2026-12-04**.
Status: **draft for owner review**. It contains no Rust implementation, acquired market corpus,
qualified mathematical kernel, empirical result or authorization for live trading.

## Find the counterexample

Human and owner-authorized agent contributions are welcome. Pick one bounded challenge,
find a missing case, and bring reproducible evidence. [Start here](community/README.md).

## Start here

| To understand… | Read |
|---|---|
| The product, boundaries and binding requirements | [PHOBOS PRD](docs/prd/PHOBOS-PRD-v0.1.0.md) |
| How a requirement will be verified | [Requirement registry](requirements/phobos.json) |
| What passes a spec check versus a research gate | [Evaluation policy](plans/EVAL.md), [gate registry](requirements/gates.json) |
| Architecture and research contracts | [RFC index](docs/rfcs/README.md) |
| The first empirical experiment | [EXP-001 protocol](research/experiments/EXP-001/PROTOCOL.md) |
| What the first Rust milestone actually builds | [M1 plan](plans/M1.md) |
| What remains undecided | [Open questions](docs/decisions/OPEN-QUESTIONS.md) |
| The ten hypotheses and their falsification rules | [Hypothesis registry](research/hypotheses/REGISTRY.md) |
| How the original brief maps into this specification | [Source coverage](docs/decisions/SOURCE-COVERAGE.md) |

## GitHub execution map

[Project](https://github.com/users/copyleftdev/projects/7) · [Issues](https://github.com/copyleftdev/phobos/issues) · [Milestones](https://github.com/copyleftdev/phobos/milestones) · [CI](https://github.com/copyleftdev/phobos/actions/workflows/specification.yml)

The [GitHub alignment plan](plans/github/README.md) maps the specification to milestone epics,
delivery work, decisions, hypotheses, gate reviews and EXP-001. Every requirement has exactly one
primary delivery issue. See the [requirement-to-issue map](plans/github/TRACEABILITY.md) and
[full backlog](plans/github/PREVIEW.md). `make github-check` checks coverage and dependency integrity.

## The contract

Every conclusion must answer six questions: What was claimed? What information was available?
What could falsify it? What actually ran? What did it cost? Can someone else reproduce it?

The sequence is mathematical qualification → observable market integrity → synthetic controls →
empirical validation → economic qualification → prospective evaluation. These are evidence stages,
not proofs of future profitability.

```sh
make quick   # schema, fixture, requirement and local-link checks
make check   # quick + bounded contract reference checks + deliberate mutations
```

The checks use Python 3 and `jsonschema` (`python3 -m pip install -r requirements-dev.txt`).
They validate this specification and small reference contracts only. They do not run Rust,
TLC, market backtests, statistical power analysis or financial qualification.
See [verification scope](tools/README.md) for the exact limits.

## Repository map

`docs/` explains the product and decisions; `requirements/` owns the machine-readable trace map;
`specs/` defines mathematical and boundary contracts; `schemas/` and `fixtures/` define artifact
shapes; `research/` holds hypotheses and protocols; `plans/` defines exits; `reference/`,
`universes/`, `invariants/` and `counterexamples/` hold verification specifications.
No license has been selected. No provider or crate listed here has been qualified.
