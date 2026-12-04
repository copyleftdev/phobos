# RFC-0003 — Data and temporal integrity

Status: proposed · Version: 0.1.0 · Date: 2026-12-04

Requirements: PHO-DAT-01, PHO-DAT-02, PHO-DAT-03, PHO-DAT-04, PHO-DAT-05, PHO-DAT-06, PHO-DAT-07, PHO-DAT-08.

## Four stores

A: raw journal archives exact provider payloads plus acquisition identity, source, retrieval time,
request parameters, terms/eligibility and content digest. B: canonical versioned events preserve
raw provenance and normalization versions. C: point-in-time features preserve input and fitted-state
lineage. D: experiments preserve protocols, parameters, manifests, outputs and counterexamples.

Writes are staged, verified and atomically committed under the chosen durability profile. An
interrupted write never appears complete. Corrections append replacements with supersession edges;
readers pin an immutable dataset version. Schema migration creates new artifacts and never rewrites
the raw journal. Arrow/Parquet/DataFusion/SQLite are candidates, not yet an adopted physical format.

## Temporal contract

Preserve exchange event, publication, provider capture, local receipt and strategy-available times
where known. Use integer time with declared epoch, resolution, uncertainty and clock domain.
Missing timestamps are missing. Source timestamps do not have to form a clean chronology because
clocks differ; preserve contradictions and qualify them instead of silently clamping values.

For event e, derive a conservative availability upper bound A(e) from documented evidence. A feature
at decision d is eligible only if every required input, revision, fitted artifact and dependency
has A <= d. If the upper bound is unknown, latency-sensitive eligibility fails. Never infer
historical strategy availability solely from historical exchange time or today's download time.
An approximation is explicitly versioned and restricts allowable horizons and claims.

Replay order is a pinned tuple `(available_upper, source_rank, stream_rank, source_sequence,
record_ordinal)`. Ordinals are assigned from immutable input order, never hash-map iteration.
Adapters define sequencing for channels without sequence numbers. Source-sequence contradictions
with availability bounds require adapter-specific repair or rejection, not arbitrary sorting.
Cross-venue tie-breaking is deterministic but supplies no evidence of economic causal order.
Decision scheduling pins whether same-tick events precede the decision.

## Books and joins

Validate snapshot/delta linkage, sequence continuity, checksums where provided, nonnegative size,
valid ticks and non-crossed states under documented venue semantics. Quarantine on gap, conflict,
corruption or unexplained crossed book. Resume only after a qualifying snapshot plus continuous
updates; preserve the lost interval. Exact duplicates may be ignored only after identity/content
agreement; conflicting duplicates remain evidence of corruption.

Point-in-time joins select the latest eligible revision, not the latest eventual revision.
Cross-venue feature joins declare maximum age and synchronization uncertainty. A funding figure,
fee schedule, delisting or margin rule becomes usable according to its publication/availability,
not the period it describes. Instrument specifications and corporate/contract transformations
are point-in-time dependencies as well.

## Acceptance

A future-only data mutation must leave every earlier feature and decision byte-identical within
D1. Test gaps, contradictory clocks, delayed revisions, timestamp ties, stale data, duplicate
conflicts and crash recovery. Validate actual reconstruction with independent snapshot anchors.
A completeness report is channel-specific; partial liquidation feeds remain partial.
