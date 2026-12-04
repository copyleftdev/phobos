# Mathematical qualification dossier template

Status starts `unqualified`. No blank field counts as evidence. Record primitive ID, version,
requirement IDs, hypothesis justification, implementer and independent verifier.

| Required section | Required content |
|---|---|
| Definition | Formula/algorithm, domain, codomain, units, conventions and reference derivation |
| Assumptions | Distribution, independence, stationarity, sampling and conditioning limits |
| Validity | Missingness, nonfinite inputs, degeneracy, empty/minimum samples, overflow and typed outcomes |
| Numerics | Algorithm, stability argument, convergence, absolute/relative/ULP budgets and acceptance logic |
| Reference | Independent oracle identity, shared dependencies, precision ladder and stabilized anchors |
| Properties | Invariants with domains; metamorphic transforms with justified preconditions |
| Adversaries | Extreme magnitudes, cancellation, near-singularity, heavy tails and boundary inputs |
| Mutation | Planted fault, required failure, exposure witness and surviving mutations |
| Cost | Time/memory complexity, bounded resource behavior and performance measurements |
| Reproducibility | Compiler, target, backend, contraction, SIMD, reduction tree and seed policy |
| Evidence | Source revision, immutable input/output digests, commands, failures and review verdict |

Record unresolved limitations and qualification range. Wider domains require new evidence.
A faster implementation is a new qualification candidate even if its API is unchanged.
