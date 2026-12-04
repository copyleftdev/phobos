# NUM-ROBUST-Z-001 — Trailing robust normalization

Status: specified, unqualified. Serves PHO-FOR-03. Intended for H001/EXP-001.

Given finite scalar x at decision d and at least n_min eligible trailing reference observations,
let m be their median and a be the median of absolute deviations from m. For odd sample count the
median is the middle ordered value; for even count it is the real arithmetic midpoint of the two
middle values, evaluated without avoidable floating-point overflow. Define z=(x-m)/(1.4826*a).
The factor is pinned as decimal 1.4826; implementation rounding is part of the numerical profile.

Proposed reference window: observations in [d-W,d), evaluated by the declared time axis, with all
availability upper bounds <= d. Exclude the target observation from its own reference distribution.
W, n_min, resampling, equal-timestamp handling and axis are protocol parameters. The formula does
not justify mixing incomparable units or changing market instruments.

Return `InsufficientObservations` below n_min, `MissingInput` for required missing x,
`NonFiniteInput` for nonfinite values, `ZeroDispersion` when a=0, and `NumericalFailure` for
unrepresentable output. Missing reference observations are handled by the feature's explicit
policy; they do not become zero. Zero MAD does not imply every sample equals the median.

Anchor: reference [1,2,3,4,5], x=6 yields m=3, a=1, z=3/1.4826. Constant reference [2,2,2]
yields ZeroDispersion. [0,0,0,1,2] also has zero MAD. Translation leaves z unchanged; positive
scaling of both reference and x leaves z unchanged; negative scaling flips z. Finite-precision
metamorphic comparisons use the frozen budget, not unconditional bitwise equality.

Required adversaries: huge equal-sign middle values, opposing extremes, subnormal dispersion,
near-zero dispersion, ties, future inputs, missing current value and insufficient reference count.
Oracle: independent sorted high-precision definition. Error budgets, W and n_min remain OQ-04/05;
this dossier is not qualified. Quantiles beyond the median require a separately pinned convention.
