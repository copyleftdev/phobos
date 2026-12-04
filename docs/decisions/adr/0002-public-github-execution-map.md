# ADR 0002 — Public GitHub execution map

Status: adopted for repository setup · Date: 2026-12-04

## Context and authorization

The owner requested a public GitHub repository with Projects, issues and milestones aligned to
the PHOBOS specification, and selected `copyleftdev` as the owner. Repository and Project publication
are authorized by that request. This does not approve scientific protocols or authorize holdout access.

## Decision

Publish `copyleftdev/phobos` and the public “PHOBOS — Research & Qualification” Project. Use nine
M0–M8 milestones and epics, 21 primary delivery packages covering all 51 requirements, 12 decision
issues, ten hypothesis issues, nine scoped gate-review issues and EXP-001. Preserve stable plan
keys and record remote identities in `plans/github/state.json`.

Use native parent/sub-issue and blocked-by relationships. Project fields separate work status from
research evidence. Keep dates and personal assignees unset rather than inventing commitments.
Publish issue forms, a PR template and CI for specification and offline GitHub-plan integrity.

## Authority and maintenance

The PRD and registries remain authoritative. GitHub issue closure is not qualification. A green CI
run validates specification contracts and mapping, not mathematics, market behavior or profitability.
Future scientific evidence must retain its independent review and immutable identities.

`make github-check` validates the local projection. `python3 tools/github_audit.py` reads remote
state and reports drift. Administrative scripts require explicit invocation and do not automatically
close issues, change gate outcomes or authorize research. Initial issue source links pin commit
972e48d441b3b695ed18af38905f895d31f65509; later normative revisions require updated evidence links.

The repository is public without an assigned license pending OQ-11. No dataset, credentials,
local connector state or private workstation paths were included in the initial publication.
