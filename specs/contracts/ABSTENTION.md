# Typed validity and abstention

Use a tagged outcome: `estimate` or `abstention`. An estimate's payload is valid only inside its
qualified domain; an abstention carries one or more typed reasons and evidence. Never encode
abstention as zero return, 0.5 probability, NaN, an empty array or a successful empty trade.

| Reason | Trigger | Recovery |
|---|---|---|
| InsufficientObservations | Minimum eligible sample unmet | Wait for eligible observations |
| MissingInput | Required channel or field absent | Restore input or use a separately qualified model |
| CorruptData | Sequence, checksum or value integrity failure | Quarantine and resynchronize |
| StaleInput | Age exceeds frozen limit | Obtain eligible fresh input |
| UnknownAvailability | No defensible availability bound | Restrict claim or reject dataset |
| UnqualifiedInput | Domain or dependency lacks qualification | Complete qualification |
| NonFiniteInput | Unsupported NaN/infinity | Correct upstream data; retain failure |
| ZeroDispersion | Normalizer denominator is zero | Abstain; no arbitrary epsilon |
| NumericalFailure | Precision/overflow/algorithm failure | Diagnose and requalify |
| OptimizationFailure | Convergence/constraints not satisfied | Retain failed fit |
| InvalidAssumption | Model assumptions contradicted | Select qualified alternative or stop |
| UnrecognizedRegime | State support insufficient | Review model support |
| OutOfDistribution | Frozen OOD criterion exceeded | Abstain and review |
| ExcessiveUncertainty | Frozen uncertainty bound exceeded | Collect evidence |
| ExecutionEstimateUnavailable | Cost/fill inputs unqualified | Do not publish executable EV |
| EconomicQualificationFailed | Economic gate not satisfied | Retain predictive result with limited claim |

An unavailable economic estimate need not erase a valid descriptive statistic. Qualification flags
are stage-specific; the public result must make their limits explicit. Recovery never mutates old
outputs or retrospectively changes what an earlier decision knew.
