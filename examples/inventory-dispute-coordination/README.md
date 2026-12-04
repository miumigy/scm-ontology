# Worked example — inventory dispute coordination

A worked example of cross-company coordination through the canonical layer,
taken from the SCM Ontology Playground simulator
([live demo](https://miumigy.github.io/scm-ontology/playground/)).
See also the companion examples:
[shipment delay](../shipment-delay-coordination/),
[demand surge](../demand-surge-coordination/),
[quality hold](../quality-hold-coordination/).

Three companies — a manufacturer, a logistics operator (3PL) and a retailer —
each keep their own local vocabulary. When a stock discrepancy appears, they
negotiate in their own terms; every term is translated through a canonical
form, so the companies agree on the *meaning* without giving up their own
words or IDs.

All identifiers and values are synthetic. Quantities other than the disputed
difference itself are read from the simulator's live state at run time.

## Scenario

A cycle count at one of the logistics operator's distribution centres finds
book stock and physical stock **200 units apart**. Nobody knows the cause yet.

The disputed 200 units are **not** silently absorbed and the book value is
**not** overwritten. The difference is segregated as *disputed* — excluded
from available stock — while the investigation continues. This is the same
stance the ontology takes toward unmapped terms: what is unresolved stays
explicit (`no_match`) instead of being filled in by guesswork.

## Vocabulary mapping

| Speaker | Local term | Canonical form | Shared meaning |
|---|---|---|---|
| Logistics | 棚卸差異 | `InventoryDisputed` | Stock where book and actual disagree |
| Manufacturer | 所有在庫 | `InventoryPosition` | Whose stock, in which state |
| Logistics | 横持ち | `CrossDockCover` | Filling a gap from another site |
| Retailer | 確保見込み | `SecuredQuantity` | Quantity securable against inbound |
| Manufacturer | 引当順位 | `AllocationPriority` | The order in which recipients are served |

Of these, `InventoryPosition` is a governed concept in the canonical ontology
today. The other canonical names are example-level proposals, introduced here
to show how such a mapping would be recorded; they are not yet in the
registry. Nothing in this example mutates the canonical model — it is an
illustrative record, not Canonical Truth.

## Coordination flow

1. **Logistics — detect & share.** "Detected an inventory discrepancy. Book
   and actual differ by 200. Until the cause is known, the difference stays
   out of available stock, held as disputed." （棚卸差異 → `InventoryDisputed`)
2. **Manufacturer — state the impact.** "In our owned-stock terms it is a
   write-down, but we do not use it for ship / no-ship decisions. We will all
   keep it flagged as disputed." （所有在庫 → `InventoryPosition`)
3. **Logistics — propose a countermeasure.** "Cross-dock cover from another
   DC, arriving in 2 days. The investigation continues in parallel."
   （横持ち → `CrossDockCover`)
4. **Retailer — agree, with a condition.** "Agreed if the cover lands in
   2 days. One condition: prioritize allocation to the area served by the
   affected DC until it arrives." （確保見込み → `SecuredQuantity`)
5. **Manufacturer — agree.** "Priority allocation is fine. Agreed."
   （引当順位 → `AllocationPriority`)

Consensus is therefore **conditional**, not a bare yes: the retailer's
condition (priority allocation until the cover arrives) is part of the
agreement and is recorded with it.

## Decision lineage

| Stage | Record |
|---|---|
| Snapshot | `InventoryDisputed(200)` at the affected DC; the 200 units segregated from available stock, book value untouched |
| Execution | Cross-dock cover arranged from another DC (quantity = min(200, source DC available)), arriving in 2 days; priority allocation to the affected area in force until arrival |
| Evaluation | Cause established later: damage in transit. Recorded as `DisputeResolved(cause=damage)`; the disputed amount is written off and the dispute flag cleared — only at this point does the book position change |

## What this example is — and is not

- The dialogue in the simulator is a **scripted playback**: the wording and
  the conditions are fixed per event type, while the quantities come from
  the live simulation state. On consensus, the agreed countermeasure is
  **executed for real** against that state (stock moves, arrivals are
  scheduled). It demonstrates translation and consensus recording, not
  agent inference.
- This example records one event type end to end. The simulator's three
  other coordination scripts are lifted the same way in the companion
  examples: [shipment delay](../shipment-delay-coordination/),
  [demand surge](../demand-surge-coordination/) and
  [quality hold](../quality-hold-coordination/).

The machine-readable record of this scenario is in
[`inventory-dispute.yaml`](inventory-dispute.yaml).
