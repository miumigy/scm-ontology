# Worked example — quality hold coordination

A worked example of cross-company coordination through the canonical layer,
taken from the SCM Ontology Playground simulator
([live demo](https://miumigy.github.io/scm-ontology/playground/)).
See also the companion examples:
[inventory dispute](../inventory-dispute-coordination/),
[shipment delay](../shipment-delay-coordination/),
[demand surge](../demand-surge-coordination/).

Three companies — a manufacturer, a logistics operator (3PL) and a retailer —
each keep their own local vocabulary. Every term in the negotiation is
translated through a canonical form, so the companies agree on the *meaning*
without giving up their own words or IDs.

All identifiers and values are synthetic. Quantities are read from the
simulator's live state at run time.

## Scenario

A lot check at one distribution centre moves **600 units out of available
stock into a quality hold** (the canonical inventory state BLOCKED). The held
lot itself is not in dispute — it simply cannot ship until inspection
clears it. The problem to coordinate is the hole it leaves: the DC's
available stock drops by 600 and replenishment to its area runs thin.

The companies first establish, through the canonical lot identity, that they
are talking about the **same lot** — then they arrange cover from another DC
without touching the held lot.

## Vocabulary mapping

| Speaker | Local term | Canonical form | Shared meaning |
|---|---|---|---|
| Logistics | 品質保留 | `QualityHold` | Stock that cannot ship until cleared |
| Manufacturer | 出荷ロット | `LotIdentity` | Whether it is the same production lot |
| Logistics | 横持ち | `CrossDockCover` | Filling a gap from another site |
| Retailer | 確保見込み | `SecuredQuantity` | Quantity securable against inbound |
| Manufacturer | 検査結果 | `InspectionResult` | The pass / fail judgement |

None of these canonical names is a governed concept in the canonical
ontology registry today; they are example-level proposals, introduced to
show how such a mapping would be recorded. Nothing in this example mutates
the canonical model — it is an illustrative record, not Canonical Truth.
`CrossDockCover` and `SecuredQuantity` also appear in the
[inventory dispute](../inventory-dispute-coordination/) example, with the
same meanings — the mapping is written once and reused across cases.

## Coordination flow

1. **Logistics — detect & share.** "Detected a quality hold: 600 units
   moved out of available stock for a lot check. The lot ID is shared in
   canonical form." （品質保留 → `QualityHold`)
2. **Manufacturer — state the impact.** "The lot ID matches our shipment
   lot. We will share our inspection results too. We agree to treat it as
   held." （出荷ロット → `LotIdentity`)
3. **Logistics — propose a countermeasure.** "Cross-dock cover from
   another DC, arriving in 2 days. The held lot stays untouched."
   （横持ち → `CrossDockCover`)
4. **Retailer — agree, with a condition.** "The cover keeps replenishment
   to our area going. Agreed — on condition that when the hold is
   released, the cross-docked quantity is adjusted back."
   （確保見込み → `SecuredQuantity`)
5. **Manufacturer — agree.** "Agreed, including the return adjustment. We
   will share the inspection results within 2 days."
   （検査結果 → `InspectionResult`)

The consensus is **conditional**: the retailer's return-adjustment
condition is part of the agreement and is recorded with it, alongside the
manufacturer's commitment to deliver the inspection result within 2 days.

## Decision lineage

| Stage | Record |
|---|---|
| Snapshot | `QualityHold(600, BLOCKED)` at the affected DC; the lot identified across companies via the canonical lot identity; available stock −600 |
| Execution | Cross-dock cover arranged from another DC (quantity = min(400, source DC available)), arriving in 2 days; the held lot is not touched |
| Evaluation | 2 days later the inspection passes for all 600 units: `HoldReleased(600, pass)` — the held quantity returns to available stock, and the recorded return-adjustment condition becomes due against the cover that arrived the same day |

## What this example is — and is not

- The dialogue in the simulator is a **scripted playback**: the wording and
  the conditions are fixed per event type, while the quantities come from
  the live simulation state. On consensus, the agreed countermeasure is
  **executed for real** against that state (cover is shipped, the hold is
  released on schedule). It demonstrates translation and consensus
  recording, not agent inference.

The machine-readable record of this scenario is in
[`quality-hold.yaml`](quality-hold.yaml).
