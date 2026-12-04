# ADR 0001 — Specification package and evidence boundaries

Status: proposed · Date: 2026-12-04

## Context

The owner supplied HR-PRD v0.1.0 and requested a specification in the style of their local
`-spec` projects. Mire, Opifex and mesh-conductor use permanent requirement IDs, RFCs, trace maps,
explicit open questions and checks with deliberately broken cases.

## Decision proposed

Keep this draft in the existing PHOBOS directory. Use a readable PRD plus machine-readable JSON
registries, RFCs, schemas, positive/negative fixtures and a small executable reference suite.
JSON makes the registries readable with the standard library; this is a format variation on the
examples' YAML, not a different traceability model. No repository license or remote is selected.

Separate specification checks S1–S6 from research promotion gates G0–G8. Mark unrun work explicitly.
Do not invent passed evidence, freeze scientific thresholds or claim formal proof from a bounded
reference exploration. TLA+ model checking remains planned work with a defined scope.

## Consequences

The package can be inspected and checked immediately. Passing its checks establishes consistency
of the supplied artifacts, not M0 owner approval or completion of any scientific gate. New design
defaults remain proposals until reviewed. The existing source brief's explicit boundaries—Rust,
local-first, cryptocurrency first, no live trading and no BRAVAIS—are retained as owner constraints.
