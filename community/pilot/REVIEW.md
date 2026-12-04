# Recording a review

Append one JSON object per review event to reviews.jsonl. This file starts empty: no external
contribution or result is fabricated at launch. Record actual effort, not estimates retrofitted to
a desired productivity outcome. Keep evidence linked and public; redact sensitive material.

Required fields: event_id (unique), submission_url, challenge_id, submitted_at (UTC ISO timestamp),
reviewed_at (UTC ISO timestamp), verdict (pending/useful/rejected/duplicate/withdrawn),
review_minutes (nonnegative actual incremental minutes, or null when unknown), origin
(human-only/human-directed-agent/owner-authorized-self-directed-agent/unknown), discovery
(GitHub search/label listing/repository page/shared link/operator assignment/other/unknown),
internal (boolean), evidence (nonempty explanation/reproduction reference), reviewer (public handle).
A useful verdict requires positive recorded review time and a linked reproducible artifact in evidence.

Use the challenge submission form or PR disclosure as the origin source. If unavailable, write
unknown; do not infer from a bot-looking handle. Every revision of a submission keeps its original
submitted_at, challenge_id and internal flag. Minutes accumulate across events; verdict and
self-reported metadata use the latest event. Retain earlier incorrect assessments and explain the
correction in the next evidence entry. event_id is never reused.

Run `make pilot-check` to validate allocation and review records; `make pilot-report` prints
counts and review effort. The report is based only on recorded events: it explicitly does not infer
that unrecorded GitHub submissions do not exist. Inspect all pilot-labeled issues and linked PRs
before describing the snapshot as complete. No automated crawler or scheduled reviewer is installed.

At the deadline, review arrival timestamps, keep pending cases visible, and report limitations and
operator overlap. Do not treat two PRs from the same controller as independent agent populations.

The Community pilot report workflow runs on record changes and manual dispatch, publishing a
read-only Actions summary. It does not collect unrecorded submissions or measure review time for you.
