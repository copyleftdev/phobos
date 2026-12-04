# Acquisition and corpus qualification plan

All providers below come from the supplied brief. Coverage, current APIs, pricing, licensing and
fitness have **not been verified** in this specification task. Vendor qualification is work before
use or purchase; names here are candidates, not recommendations based on current market research.

| Tier | Required content | Principal eligibility questions |
|---|---|---|
| 0: metadata | IDs, contract/tick/lot specs, margins, funding, sessions, fees, listings/delistings, status | Point-in-time revisions? Exact contract and fee semantics? |
| 1: microstructure | Trades, aggressor, BBO, L2 snapshots/deltas, sequence/timestamps, optional L3 | Reconstructible book? Ordering, clock and loss bounds? |
| 2: positioning | Open interest, funding, basis, mark/index, liquidations, expiration, leverage proxies | Publication lag, revisions, partial reporting? |
| 3: options | Quotes/trades, IV surface, skew, term structure, Greeks, put/call activity, OI | Stale quotes, model provenance, calculation availability? |
| 4: context | Rates, credit, releases, vol indices, cross-asset returns, calendars, vintages | Original release and historical revision available? |
| 5: sentiment | News, searches, social, surveys, fear/greed indices | Publication/capture lag, edits, bias; supplemental only |

| Candidate | Intended investigation |
|---|---|
| Tardis.dev | Qualify samples for historical crypto microstructure and positioning before archives |
| Binance Data Vision | Historical spot/futures candidates and independent comparisons |
| Direct exchange APIs | Capture and cross-validation with venue-specific semantics |
| Databento | Later institutional equities, futures and options |
| Alpaca | Later equities/options experiments and paper evaluation |
| Cboe DataShop | Later options and volatility |
| FRED / ALFRED | Macro observations and vintage data |
| GDELT | News/events as supplemental context |
| Alternative.me | External declared-sentiment benchmark |

## Initial acquisition procedure

1. Select comparable BTC/ETH spot/perpetual instruments on two documented venues; record contract,
   quote/settlement asset, linear/inverse semantics, operational period and licensing.
2. Qualify small samples including ordinary intervals, high-volume events, sequence gaps and revisions.
3. Preserve payloads and prove reconstruction/completeness against independent anchors.
4. Assign per-channel eligibility for forecasts, latency-sensitive replay and execution estimates.
5. Estimate storage/compute cost and independent-episode power; only then propose broader acquisition.

Target three to five years if justified and available. Include systemic panic, bubbles, squeezes,
cascades, counterparty failures, stablecoin dislocations, regulatory/macro catalysts, recovery,
low-volatility equilibrium and persistent trends. Candidate historical windows from the brief:
March 2020, the 2021 cycle, Terra/FTX 2022 and later deleveraging, subject to actual venue/feed coverage.
Use ordinary intervals as negative controls. Record event selection and labels before evaluating
outcomes, preserve survivorship/delisting context, and avoid counting one shock many times.

A sample qualification report records missing fields/channels, gaps, duplicate conflicts, timestamp
uncertainty, adapter/version, independently checked anchors, permitted uses and rejected uses.
Lack of liquidation reports alone is never evidence that liquidations did not occur.
