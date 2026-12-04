# Draft artifact shapes

JSON Schema draft 2020-12. Objects are closed and strings/arrays bounded. Registries, manifest and
binary forecast examples are validated by `make quick`. The forecast schema is the initial binary
case only; continuous distributions and full canonical market events require later schemas.

Cross-field rules checked by tools/check.py on forecast fixtures: lower <= probability <= upper,
unique regime names and posterior sum within 1e-12. This fixture tolerance is a specification-test
constant, **not** a frozen scientific numerical budget. Runtime tolerance is a future dossier field.
The uncertainty interval in this initial shape bounds the reported probability estimate; predictive
outcome intervals need a different shape. JSON NaN/Infinity are forbidden.

Schema validity does not establish hash existence, temporal lineage, valid units, independent
review, actual economic qualification or honest provenance. Those require semantic verifiers.
Bounds in these draft shapes are serialization proposals, not qualified market limits. The
manifest uses deliberately fake digests in examples; they must never be used as research evidence.
