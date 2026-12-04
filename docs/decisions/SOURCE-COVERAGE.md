# Coverage of the supplied HR-PRD

The supplied text is the design input, not an independently verified literature or vendor review.
This table maps all 26 sections to maintained artifacts. Source material is reorganized; formulas
and constraints are refined in RFCs without implying completed research.

| Source section | Maintained location |
|---|---|
| 1–2: abstract, question, hypothesis/null | PRD §§1–4 |
| 3: H001–H010 | research/hypotheses/REGISTRY.md |
| 4: objectives and exclusions | PRD §3; PHO-GOV requirements |
| 5: mathematical stack | docs/research/STACK.md; RFC-0002 |
| 6: qualification | specs/mathematics/DOSSIER.md; RFC-0002 |
| 7: mathematical domains | PRD §7; STACK.md |
| 8: pressure and latent regimes | RFC-0004; robust-normalization dossier |
| 9: cascades | RFC-0005 |
| 10–11: data and acquisition | docs/research/DATA-PLAN.md |
| 12: data architecture and time | RFC-0003; temporal contract |
| 13: simulation and universes | RFC-0006; universes/REGISTRY.md |
| 14: adversarial verification | plans/EVAL.md; invariants/CATALOG.md |
| 15: falsification and governance | RFC-0007; EXP-001 |
| 16: forecasting | RFC-0004; forecast schema |
| 17: economics | RFC-0008 |
| 18: promotion | plans/EVAL.md; requirements/gates.json |
| 19: abstention | specs/contracts/ABSTENTION.md |
| 20: workspace | RFC-0001; plans/M1.md |
| 21: manifest | RFC-0001; manifest schema |
| 22: agents | PHO-GOV-05; RFC-0007 |
| 23: milestones | plans/ROADMAP.md |
| 24: first experiment | research/experiments/EXP-001/PROTOCOL.md |
| 25: reading and replication | docs/research/READING.md |
| 26: success | PRD §9; RFC-0001 |

## Clarifications introduced by this package

- Unknown availability is not reconstructed from event time without a documented bound.
- Model, normalizer and metadata availability are part of feature eligibility.
- MAD's 1.4826 factor is a convention, not a distribution-free standard-deviation guarantee.
- Marked Hawkes branching ratios must include the mark contribution; the unmarked alpha/beta
  matrix cannot be applied unchanged to arbitrary marks.
- Holdout access is one authorized evaluation transaction; repeat access retires confirmatory use.
- Costs already embedded in simulated execution prices must not be subtracted again.
- A failed effect test and proof of no economically meaningful effect are different conclusions.
- S checks can pass while every G gate remains not-run or blocked.
