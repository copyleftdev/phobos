# RFC-0002 — Numerical qualification

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-NUM-01, PHO-NUM-02, PHO-NUM-03, PHO-NUM-04, PHO-NUM-05, PHO-NUM-06.

## Scope

M1 qualifies compensated summation, log-sum-exp, median/quantile/MAD and a deliberately small
rolling-moment surface. A numerically convenient library function is not qualified merely because
it has a familiar name. Every adopted primitive gets a dossier, frozen domain and budget.

Use Neumaier/Kahan compensation for reductions where justified; stable algebra for cancellation;
log-domain likelihoods; Welford/Chan with periodic recomputation for rolling moments; QR/SVD for
ill-conditioned problems; regularization/shrinkage for covariance; robust estimators for outliers;
Student-t/EVT models for heavy tails; square-root methods for unstable filters. These are candidate
responses to failure modes, not claims that one method solves every input.

## Error contract

For reference r and computed x, use the dossier's absolute/relative acceptance rule, for example
`abs(x-r) <= atol + rtol*abs(r)`, with a separately specified ULP criterion where meaningful.
A dossier states whether criteria are conjunctive or alternative and how subnormals, signed zero,
overflow, near-zero references and ill-conditioned inputs are handled. No universal epsilon.
Report conditioning or abstain outside the qualified domain. Increasing precision cannot fix a
wrong definition, a wrong input or an oracle sharing the same bug.

Reference calculations support 128, 256 and 512 bits and escalation with recorded stabilization.
Independent NumPy/SciPy/Statsmodels/R/MPFR/SymPy or independently derived algorithms are verification
options, not production requirements. An oracle must disclose shared algorithms and libraries.

## Determinism

D1: bitwise replay inside a pinned, qualified environment. D2: cross-architecture agreement inside
per-primitive tolerances. D3: statistical reproducibility across independent generated populations.
Record compiler, flags, target, backend, CPU features, contraction, reduction order and stream
allocation. Seeding alone establishes none of these levels. Parallel reductions use a specified
partition/merge tree. Exact ledgers use checked units and rounding; model floating-point values
cannot silently enter financial accounting.

## Qualification and failures

Require positive anchors, degenerate cases, properties, metamorphic relations, differential tests,
mutations, complexity and performance bounds. Reject nonfinite input unless the dossier explicitly
assigns it meaning; log-domain negative infinity may represent a valid zero probability in a
qualified routine, while an unexplained NaN never represents an estimate.

No primitive is qualified by this specification package. M1 exits only when its actual Rust
implementation and independent oracle satisfy the frozen dossiers and G0–G2 evidence review.
