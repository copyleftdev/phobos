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
