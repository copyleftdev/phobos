# Candidate stack and qualification policy

Status: proposed inventory from the HR-PRD; no versions, licenses, maintenance or security posture
have been assessed here. A dependency dossier must pin version/source/digest, license compatibility,
maintenance evidence, security findings, platform support, deterministic behavior, numerical
validation, transitive graph and replacement strategy before adoption. The project license is open.

| Candidate | Intended responsibility |
|---|---|
| faer | Dense linear algebra |
| nalgebra | Small state-space operations |
| ndarray | Research arrays |
| statrs | Distributions and special functions |
| argmin | Numerical optimization |
| rug / MPFR | Arbitrary-precision reference calculations |
| accurate | Compensated operations |
| rustfft | Spectral analysis |
| sprs | Sparse algebra |
| libm | Portable mathematical functions, qualified per environment |
| rand_chacha | Seeded simulation; stream derivation still specified by PHOBOS |
| rust_decimal | Exact decimal financial arithmetic with checked range/rounding |

Avoid adopting overlapping linear-algebra backends without a demonstrated use case and conversion
error budget. Exact financial types must encode assets, scales and rounding independently of the
chosen crate. A crate's existence does not establish fitness or a qualified implementation.

Infrastructure candidates: arrow, parquet, datafusion, memmap2, zstd, blake3, rusqlite, rayon,
tokio, reqwest, tokio-tungstenite, databento and serde. Connector/network crates cannot become
numerical-kernel dependencies. Memory mapping does not remove corruption or durability obligations.

Verification candidates: proptest, cargo-mutants, cargo-fuzz, loom, criterion, cargo-nextest,
cargo-deny and Miri. Use concurrency tools where shared-state behavior exists, not as ceremonial
checkboxes. NumPy, SciPy, Statsmodels, R, GNU MPFR, SymPy and independent algorithms are reference
options, not runtime dependencies. BRAVAIS is excluded, including indirect imports and vendoring.
