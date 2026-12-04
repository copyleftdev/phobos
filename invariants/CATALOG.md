# Invariant and counterexample catalog

| ID | Invariant | Required planted fault / counterexample |
|---|---|---|
| INV-001 | Eligible input and fitted state availability <= decision time | Late revision included retroactively |
| INV-002 | Future-only changes preserve earlier decisions | Normalizer fit on whole dataset |
| INV-003 | Probabilities finite, bounded and normalized | Negative probability or posterior sum drift |
| INV-004 | Quantiles monotone under fixed convention | Incorrect interpolation/index |
| INV-005 | Covariance symmetric and PSD within qualified tolerance | Asymmetric update or negative eigenvalue |
| INV-006 | Likelihood/intensity valid within model domain | Self-excitation at own timestamp or negative intensity |
| INV-007 | Factorization reconstructs inputs within budget | Corrupt triangular factor |
| INV-008 | Stationary Hawkes branching radius below bound | Supercritical branch matrix |
| INV-009 | Per-asset ledgers conserve with explicit external flows | Fee sign reversal or dropped fill |
| INV-010 | Missingness is distinct from zero | Missing liquidation mapped to zero |
| INV-011 | Gaps keep books ineligible until resync | Delta applied across unfilled gap |
| INV-012 | Final holdout requires frozen hash and human authorization | Access before authorization or second access |
| INV-013 | Gate pass requires evidence and eligible status | Not-run converted to pass |
| INV-014 | Replay order and RNG allocation are deterministic | Thread ID used as random stream identity |

Each implemented check must identify inputs, qualified domain, expected failure and exposure witness.
The current executable reference suite exercises INV-001/002 and a bounded portion of INV-012 only.
Schema/mutation checks exercise artifact constraints, not the future scientific implementations.
