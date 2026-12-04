# Verification scope

`check.py` validates four schemas, two registries, explicit positive/negative fixtures, verbatim
PRD traceability, role separation, RFC presence and local Markdown file links. It does not validate
external URLs, Markdown anchors, numerical budgets, scientific claims, real artifact hashes or
actual implementation behavior. Draft forecast cross-field rules are documented in schemas/README.md.

`reference/check_contracts.py` checks availability boundaries and a finite holdout lifecycle.
The abstract lifecycle assumes the human authorization event is authentic; production identity,
protocol-hash binding, tamper resistance, durable audit and concurrency are not modeled. Its
five reachable states demonstrate freeze/authorization/access/retirement transitions only.
It is not a TLA+ proof or a test of Rust code. The temporal reference tests eligibility IDs, not
full features, fitted-state lineage, book reconstruction or fills.

`mutations.py` copies the package into temporary directories, introduces one fault at a time and
requires rejection by the expected gate. The source package is never mutated. Six additional
reference faults are checked against exact invariant messages. A passing mutation suite only
supports the sensitivity of these checks to these faults.

Run `make quick` for S1–S3 and `make check` for S1–S6. Python assertions in the reference checks
must remain enabled; do not invoke with `-O` or `PYTHONOPTIMIZE`. No code automatically freezes a
protocol, accesses market data, qualifies a model or changes a scientific gate to pass.
