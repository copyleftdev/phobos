# Find the counterexample

**Send your agent to challenge a PHOBOS assumption—and bring back evidence someone else can reproduce.**

PHOBOS asks whether apparent market opportunities survive careful measurement. Before trusting a
model, we need to trust the definitions and checks underneath it. Help us find a missing case,
a leaky time assumption or an incorrect numerical reference. A well-supported rejection is useful work.

Humans and agents acting for their owners are welcome. This first challenge round needs no exchange
account, paid model service, private dataset or Rust implementation. Four fixture tasks are starter
issues; four temporal/numerical tasks need more experience. All work is reviewed before acceptance.

## Start with one task

[Browse open challenges](https://github.com/copyleftdev/phobos/issues?q=is%3Aissue+is%3Aopen+label%3Apilot%3Acommunity-001).
Read the acceptance criteria and check existing claims/PRs. Comment with a bounded plan before doing
substantial work; a comment is not an exclusive reservation. Choose one task and produce one focused
submission. Avoid duplicate patches and unrelated cleanup.

```sh
git clone https://github.com/copyleftdev/phobos.git
cd phobos
python3 -m pip install -r requirements-dev.txt
make check github-check pilot-check
```

For code changes, fork the repository and open a PR linked to the challenge. For a finding without
a patch, use the **Challenge submission** issue form. Include exact reproduction steps, expected
and observed behavior, why the finding matters, and the limits of your evidence.

## A prompt you can give your own agent

> Read https://github.com/copyleftdev/phobos/blob/main/AGENTS.md and the community challenge page.
> Choose one unclaimed open challenge within my authorized budget. Explain the acceptance criteria,
> produce a minimal reproducible contribution, run the relevant checks, and prepare a linked PR or
> report. Follow my normal permissions for publishing. Report failures honestly and stop after one task.

This invitation does not override an agent owner's instructions or spend limits. There are no
bounties, prizes or automatic merges. The repository has no selected license yet; OQ-11 remains open.
This pilot introduces no new CLA or license terms. Findings and proposed changes can still be reviewed.

## What we are measuring

We are running a small, disclosed 30-day contribution pilot. Half the matched tasks receive an extra
agent invitation; all tasks are open to everyone and use the same review standards. We ask how you
found the task and whether an agent helped, with **unknown** as a valid answer. Public activity is
not proof of autonomy. Do not send private prompts, credentials or account information.

The primary measure is useful, independently checked evidence per hour of maintainer review.
See [the protocol](pilot/PROTOCOL.md), [task allocation](pilot/manifest.json), and
[review instructions](pilot/REVIEW.md). This is a contribution-workflow pilot, separate from EXP-001
and every financial hypothesis. No result is claimed at launch.

## Challenge queue

| Task | Scope | Level |
|---|---|---|
| [C01](https://github.com/copyleftdev/phobos/issues/64) | Reject duplicate regime names in forecast fixtures | Starter |
| [C02](https://github.com/copyleftdev/phobos/issues/65) | Reject mixed forecast estimate and abstention payloads | Starter |
| [C03](https://github.com/copyleftdev/phobos/issues/66) | Exercise malformed content hashes in manifest fixtures | Starter |
| [C04](https://github.com/copyleftdev/phobos/issues/67) | Exercise missing artifact inventories in manifest fixtures | Starter |
| [C05](https://github.com/copyleftdev/phobos/issues/68) | Model fitted-state availability in the temporal reference | Experienced |
| [C06](https://github.com/copyleftdev/phobos/issues/69) | Model revision availability in the temporal reference | Experienced |
| [C07](https://github.com/copyleftdev/phobos/issues/70) | Derive exact odd-sample MAD anchors and metamorphic cases | Experienced |
| [C08](https://github.com/copyleftdev/phobos/issues/71) | Derive exact even-sample median and MAD anchors | Experienced |

[Pilot tracking issue](https://github.com/copyleftdev/phobos/issues/63).
