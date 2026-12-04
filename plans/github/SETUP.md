# Published GitHub setup

Published under the owner-selected account `copyleftdev` on 2026-12-04.

- Repository: https://github.com/copyleftdev/phobos
- Public Project: https://github.com/users/copyleftdev/projects/7
- Nine M0–M8 milestones and matching parent epics.
- 62 issues: nine epics, 21 delivery packages, 12 decisions, nine gate reviews, ten hypotheses and EXP-001.
- All 51 requirements have exactly one primary delivery issue.
- 53 native parent/sub-issue links and 86 native blocked-by links.
- Five saved views: All work, Delivery, Decisions, Research evidence and Milestone roadmap.
- Structured Status, Priority, Work kind, Research evidence, Area, Spec key, Requirements and Gates fields.
- Repository issue forms, PR template, contributor guidance and GitHub Actions specification checks.

## Verification

`make check github-check` passed. `python3 tools/github_audit.py` read the remote repository and
Project and found no mapping errors across the 62 issues/items, nine milestones and 139 native
relationships. `initial-audit.json` records that observation; future drift requires a fresh audit.

The initial Actions run passed at https://github.com/copyleftdev/phobos/actions/runs/47375270196.
Subsequent commits run the same specification and mapping checks. This is not mathematical,
empirical, economic or prospective qualification.

No issues were closed or people assigned; no delivery dates were invented. All G0–G8 scientific
statuses remain `not_run`, and Project research-evidence fields start `Not assessed`. EXP-001 is
still unfrozen and unauthorized. Local connector state, datasets and credentials remain excluded.

## Maintenance

See README.md for the administrative and read-only audit commands. State identities are recorded
in state.json; normative definitions remain in the specification. Project item work/evidence
statuses are preserved by population reruns. Unexpected native relationships are reported by the
audit instead of being deleted. No script auto-promotes a model or grants holdout authorization.
