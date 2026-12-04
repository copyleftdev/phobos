# RFC-0001 — Constitution and evidence

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-GOV-01, PHO-GOV-02, PHO-GOV-03, PHO-GOV-04, PHO-GOV-05, PHO-GOV-06, PHO-EVD-01, PHO-EVD-02, PHO-EVD-03, PHO-EVD-04.

## Decision and dependency direction

Start with `phobos-core`, `phobos-numerics`, `phobos-research` and a thin `phobos-cli` only when
needed. Core contains units, IDs, time, validity and artifact references. Numerics may depend on
core and qualified numerical crates. Research depends on core and numerics and owns early data,
features, replay and experiment modules. The CLI calls the library; the library never calls the CLI.
Connectors sit behind research adapters and cannot enter the numerical dependency graph.

Split modules into crates when dependency boundaries, compile cost or separate qualification
justify it. The long-term map is core, numerics, stats, probability, stochastic, microstructure,
behavior, econometrics, regimes, hawkes, extremes, forecast, risk, data, features, replay,
simulation, execution, validation, oracle and cli. This is a map, not an M1 scaffolding mandate.
Independent oracles belong in test/reference boundaries and do not become runtime requirements.

## Evidence objects

A hypothesis has a permanent claim ID and versioned revisions. A protocol binds one hypothesis
revision to targets, data, decisions and acceptance rules. An attempt records even a crash or abort.
A run is the resulting immutable evidence bundle. A gate decision refers to that bundle and names
its reviewer. A conclusion records one of the five product outcomes and its justified scope.
A failed gate does not delete evidence; a superseding result points back to the superseded result.

The manifest binds experiment and hypothesis IDs, specification/protocol identity, Git revision,
dirty source artifact when applicable, Cargo.lock hash, full compiler identity, architecture,
backend and versions, SIMD/FMA settings, reduction order, thread/stream policy, datasets, features,
model, parameters, execution policy, seed, virtual clock, acceptance policy and outputs.
Reproduction uses immutable artifacts, not whatever configuration happens to exist now.

The draft manifest schema uses algorithm-prefixed digest strings and explicit arrays for datasets
and outputs. Production content addressing and canonical serialization are unresolved OQ-10.
Hash bytes of archived objects; do not hash a manifest that recursively includes its own digest.
A manifest identifies an external output inventory; that inventory excludes the manifest itself.
A digest proves identity only after the referenced bytes have been verified.

## Lifecycle and failure

Draft → review-ready → frozen → authorized → evaluated → reviewed → retained.
An aborted run is retained from any execution state. A revised frozen protocol creates a new
experiment ID, references its predecessor and requires independent validation data if the old
holdout was exposed. Status transitions are append-only events; projections are rebuildable.
Schema-valid evidence can still be scientifically invalid. Gate evidence carries `pass`, `fail`,
`blocked` or `not_run` and the precise reason.

## Acceptance

Review the dependency graph, reconstruct a run from its manifest, preserve an aborted attempt,
and demonstrate that a result cannot promote itself. Specification checks cover shapes and small
contract examples only; durable storage and full reconstruction require M2 implementation.
