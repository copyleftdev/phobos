# COMMUNITY-PILOT-001 — Find the counterexample

Status: protocol specified before task publication; activation recorded separately. This is an
exploratory community-workflow pilot, not a market experiment, qualified behavioral claim or powered
confirmatory study. User authorization: implement the proposed contribution invitation and pilot.

## Question and exposure

Can a public queue of bounded, verifiable tasks produce useful external contributions at an
acceptable maintainer cost? Secondary question: does extra issue-level agent invitation change
engagement relative to ordinary contribution wording?

Eight genuine backlog tasks are paired by topic and approximate difficulty. manifest.json freezes
the task bodies, seed and SHA-256 allocation: one explicit-invitation and one standard issue per
pair. Both receive help wanted and the pilot label; only the four starter tasks receive good first
issue. Only explicit-invitation tasks receive agent-ready and extra invitation copy. The custom
label has no claimed platform ranking effect. Nothing is hidden from participants.

The repository-wide portal and AGENTS.md are shared by both arms. Therefore this comparison concerns
extra issue-level invitation, not AGENTS.md effectiveness or whether agents can discover an entirely
unadvertised repository. Cross-task exposure, self-selection, small sample size, repeated contributors
and unequal traffic prevent strong causal conclusions. No p-value or power claim is planned.

## Timing and stopping

Run for 30 elapsed days from activation after all eight issues and the portal are public. Record
UTC start/end and the protocol/manifest digest in activation.json. Freeze the allocation before any
submission. Publication means the owner-requested pilot is active; it does not authorize market data
access. At window end stop counting new arrivals in the primary cohort. Allow a seven-day review
follow-up for that cohort; unresolved submissions remain pending/censored. Do not silently extend
because activity is low. Pauses or changes are dated amendments; preserve the original window.

A maintainer may pause intake for review overload or abuse and record why. Do not auto-close a valid
report because it arrived late; classify it as outside the primary window. No spending commitment,
private runner access, mass unsolicited outreach or paid promotion is part of this pilot.

## Measurements

Primary: number of distinct useful submissions accepted after reproducible verification divided by
recorded maintainer review hours for all reviewed cohort submissions, including duplicates and
rejections. If time is zero or missing, report unavailable; never infinity or an assumed zero cost.
A useful submission meets task acceptance, is not a duplicate and adds an independently checked
fixture, reference or finding. A merged PR alone is insufficient; the review record gives the evidence.

Also report arrivals, first response/decision times where available, pending/censored cases, duplicate
and rejected rates, and results per arm and task. Unsolicited GitHub traffic has no reliable per-issue
exposure denominator: do not report a discovery conversion rate or call zero arrivals a failed model.
Analyze contributions from the same operator as related observations. Unknown operator identity
stays unknown; never deanonymize contributors.

Self-reported origin categories: human-only, human-directed-agent, owner-authorized-self-directed-agent,
unknown. Discovery: GitHub search, label listing, repository page, shared link, operator assignment,
other, unknown. Record that these are self-reports, not independently proven autonomy. Bot account
names, timestamps and writing style cannot establish agent identity. Owner/maintainer-dispatched or
setup contributions are marked internal and excluded from the external primary endpoint.

## Review and records

Submissions use the issue form or PR template. Maintainers append review events to reviews.jsonl,
with URL, challenge, verdict, review minutes, reproduction evidence and known origin. Do not put
private prompts or credentials in the ledger. Corrections append a new event for the same URL;
review minutes are incremental, and the latest verdict controls disposition. Failed and withdrawn
submissions remain recorded. Run `make pilot-report` for an honest snapshot, not a live analytics claim.

No automatic scientific gate promotion. Challenge contributions change the spec only through the
existing review/ADR rules. Treat fork code as untrusted; use the existing read-only pull_request CI,
not a privileged workflow that checks out contributor code. A claimed test pass is not independent
verification until reproduced.

## Evidence and limits behind the design

GitHub documents discovery benefits for good first issue, but not for our custom agent-ready label:
https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels

AIDev studies agent-authored contributions, not tag-caused autonomous recruitment:
https://arxiv.org/abs/2602.09185

AGENTS.md effectiveness should be tested rather than assumed:
https://arxiv.org/abs/2602.11988v3

Left to Solve offers a practical example of explicit owner-directed agent recruitment; its existence
is not causal evidence for this pilot: https://lefttosolve.com/
