# Temporal eligibility examples

Time values below are abstract integer ticks. Production clocks require the metadata in RFC-0003.
The reference check deliberately tests the availability boundary, not a complete market replay.

| Event time | Availability upper bound | Decision | Eligible? | Reason |
|---|---|---|---|---|
| 90 | 100 | 100 | Yes | Boundary is inclusive |
| 90 | 101 | 100 | No | Delayed receipt/availability |
| 90 | unknown | 100 | No | No conservative upper bound |
| 90 | 95 | 100 | Depends | Freshness and all other dependencies must pass |
| 80 | 120 | 100 | No | Revision is not retroactively knowable |

A normalizer fit at 110 cannot be used for a decision at 100 even when all raw observations were
available earlier. A catalyst with event date 90 but publication at 120 cannot enter decision 100.
An event-time-only join can therefore leak even when every plotted timestamp looks chronological.
Future-only mutation means records whose availability bounds are after d; changing the already
eligible historical dataset is a different input and need not leave the result unchanged.
