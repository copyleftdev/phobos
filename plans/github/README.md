# GitHub alignment contract

The versioned specification is authoritative. GitHub is its execution and review surface.
`plan.json` maps every requirement to exactly one primary delivery work package; related gate,
hypothesis and experiment issues link to that work without duplicating its normative wording.
`state.json`, once provisioned, records actual repository, project, milestone and issue identities.

## Mapping

| Specification | GitHub representation |
|---|---|
| M0–M8 | Repository milestone plus parent epic with native sub-issues |
| PHO-* requirements | Exactly one primary delivery issue; verbatim statements and verification methods |
| OQ-01–12 | Decision issues with rationale, owner role and downstream blockers |
| H001–H010 | Hypothesis registration/evaluation tracking; no assumed positive result |
| G0–G8 | Evidence-review issues, independent of task completion |
| EXP-001 | Protocol/experiment issue with freeze and access prerequisites |
| Community pilot | Secondary challenge issues, disclosed allocation and review-effort records |
| RFC/ADR changes | Pull request linking affected IDs, decision and evidence |
| Counterexample | Defect issue preserving failing case and qualification impact |

## Operating rules

- Preserve stable keys in issue titles and hidden markers. Do not reuse retired keys.
- Project Status tracks work: Backlog → Ready → In progress → In review → Done, with Blocked explicit.
- Research evidence is separate: Not assessed, Blocked, Under review, Passed, Failed, Inconclusive.
  A closed issue, merged PR or green spec check does not pass a scientific gate.
- A gate issue is an initial scoped review task, not lifetime qualification of every future model.
  New model/data/policy versions need new linked evidence assessments.
- Parent epics aggregate scope; native blocked-by relationships model prerequisites. No invented
  dates, assigned researchers, sprint velocity or completed work.
- Requirement registry milestones indicate when an obligation is specified; delivery can finish
  later (for example prospective evaluation is M8). Issue bodies retain both contexts.
- Decisions record a conclusion in the spec/ADR before closure. Hypothesis closure records a
  disposition, not necessarily acceptance. No closure automates protected holdout authorization.
- Unassigned accountable roles are not GitHub assignees. Assign actual people explicitly when known.

## Views

Recommended saved views: Delivery board (delivery issues by Status), M0 decisions (decision issues),
Research evidence (gate/hypothesis/experiment), and Milestone roadmap (epics grouped by milestone).
API-supported fields and views are provisioned where the authenticated permissions allow. Actual
remote state and any remaining setup are recorded separately from this plan.

## Change and reconciliation

Update the spec, registry and plan in the same PR. `make github-check` validates requirement
coverage, references, dependency acyclicity and source paths without network access. Provisioning
matches stable markers, preserves IDs and does not automatically close issues or overwrite human
research decisions. A reconciliation audit reads GitHub and compares membership and traceability.

Source/API references: [Projects API](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects),
[sub-issues](https://docs.github.com/en/rest/issues/sub-issues), and
[issue dependencies](https://docs.github.com/en/rest/issues/issue-dependencies).

## Published workspace and maintenance commands

- Repository: https://github.com/copyleftdev/phobos
- Project: https://github.com/users/copyleftdev/projects/7
- Issue/milestone/node identities: `state.json`
- Publication decision: `docs/decisions/adr/0002-public-github-execution-map.md`

```sh
make check github-check                  # local, no remote writes
python3 tools/github_render.py           # regenerate reviewable issue body drafts
python3 tools/github_audit.py            # read-only remote drift audit
python3 tools/github_admin.py setup      # create missing planned labels/milestones
python3 tools/github_project.py setup    # reconcile Project configuration and saved views
python3 tools/github_project.py populate # add planned issues and set traceability fields
python3 tools/github_project.py relationships # add missing native parent/blocker links
```

Project population preserves existing Status and Research evidence values. Plan-owned priority,
kind, area and traceability fields are reconciled from the plan. Relationship reconciliation adds
missing planned links; unexpected links are reported by the audit, not silently deleted. Scripts
never close issues or advance scientific gates. New issue creation is a separate explicit step;
retain the `phobos-plan:KEY` marker and record the returned issue identity before reconciliation.

The roadmap is intentionally unscheduled: no dates were inferred from milestone numbers. Gate and
hypothesis issues need an explicit scoped disposition, including negative or inconclusive results.

## Community pilot extension

COMMUNITY-PILOT-001 and C01–C08 add nine tracked issues without changing the 51 primary requirement
owners. The Community challenges view uses `pilot:community-001`. `agent-ready` is applied only to
the four explicit-invitation tasks; `good first issue` is limited to the four starter fixture tasks.
The remote audit checks this allocation as well as the original graph. Run `make pilot-check` for
allocation/ledger validation and `make pilot-report` for the recorded-evidence snapshot.
