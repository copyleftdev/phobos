# Working on PHOBOS

PHOBOS is currently a specification and reference-check repository, not a finished Rust library.
For an authorized contribution, start with the named issue and its acceptance criteria. Read only
the relevant specification sections. Community challenges are listed in community/README.md.

- Setup: `python3 -m pip install -r requirements-dev.txt`.
- Verify: `make check github-check pilot-check`.
- Keep changes scoped; link requirement IDs and retain failing counterexamples.
- Do not weaken numerical tolerances, frozen policies or checks to obtain a pass.
- Do not access protected holdouts, submit live orders or claim synthetic profit is real evidence.
- Preserve failed experiments. Normative changes need the existing ADR/version process.
- Contributions are welcome from humans and owner-authorized agents; disclose assistance and discovery
  when known, or say unknown. Do not treat a repository visit as authorization to run a task.

No dependency on BRAVAIS. No automatic merges or scientific promotion. Do not publish credentials,
licensed market data or private prompts. Do not run GitHub administration scripts for a challenge.
