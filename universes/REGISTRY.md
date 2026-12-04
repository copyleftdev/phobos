# Deterministic universe registry

Status: designs only; no full universe is implemented.

| ID | Universe | Required exposure |
|---|---|---|
| U001 | Null market | No incremental behavioral edge; measure false-positive rate across seeds |
| U002 | Panic cascade | Forced selling, depletion and cascade diagnostics |
| U003 | Persistent speculative bubble | Momentum persists; contrarian rule can lose |
| U004 | Fundamental collapse | No assumed recovery; false contrarian signal exposure |
| U005 | Liquidity depletion/recovery | Replenishment and execution uncertainty |
| U006 | Cross-market contagion | Transmission versus common shocks and delays |
| U007 | Data corruption | Missingness, duplicates, delays and quarantines |
| U008 | Alpha decay | Drift versus ordinary variation and regime change |
| U009 | Exchange disruption | Reject/fail fills, halt/recovery and stranded inventory |
| U010 | Structural transition | Out-of-distribution behavior and invalid assumptions |
| U011 | Heavy tails | Tail estimators and extreme-loss stress |
| U012 | Execution trap | Positive apparent gross alpha becomes nonpositive net expectancy |

Each universe version must pin generator, participants, initial state, exchange rules, seeds/streams,
expected truth, uncertainty over truth, exposure witnesses, resource limits and false-positive/
false-negative decision criteria. Maintain an explicitly planted positive-edge canary separate
from claims about realistic participant behavior. Known truth refers only to the generator.
