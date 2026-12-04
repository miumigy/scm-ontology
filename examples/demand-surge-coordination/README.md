# Worked example — demand surge coordination

A worked example of cross-company coordination through the canonical layer,
taken from the SCM Ontology Playground simulator
([live demo](https://miumigy.github.io/scm-ontology/playground/)).
See also the companion examples:
[inventory dispute](../inventory-dispute-coordination/),
[shipment delay](../shipment-delay-coordination/),
[quality hold](../quality-hold-coordination/).

Three companies — a manufacturer, a logistics operator (3PL) and a retailer —
each keep their own local vocabulary. Every term in the negotiation is
translated through a canonical form, so the companies agree on the *meaning*
without giving up their own words or IDs.

All identifiers and values are synthetic. Quantities are read from the
simulator's live state at run time.

## Scenario

Demand in one retail area jumps to **3.0× normal for 3 days** (a social-media
buzz in the simulator's storyline). Store stock in that area runs out in
about a day at the surge pace. The paired DC holds stock, but most of it is
allocated to B2B orders with due dates — it cannot simply all be released.

## Vocabulary mapping

| Speaker | Local term | Canonical form | Shared meaning |
|---|---|---|---|
| Retailer | 売行き急増 | `DemandSurge` | Demand temporarily spiking |
| Logistics | 引当 | `AllocatedQuantity` | Stock whose destination is decided |
| Manufacturer | 生産前倒し | `ProductionExpedite` | Moving production earlier in sequence |
| Retailer | 棚上限 | `ShelfCapacity` | The maximum a store can hold |
| Logistics | 引当解放 | `PriorityAllocation` | Allocation routed to the priority recipient |

None of these canonical names is a governed concept in the canonical
ontology registry today; they are example-level proposals, introduced to
show how such a mapping would be recorded. Nothing in this example mutates
the canonical model — it is an illustrative record, not Canonical Truth.

## Coordination flow

1. **Retailer — detect & share.** "Detected a sales surge: 3.0× normal for
   3 days. Store stock runs out in about a day. Sharing in canonical form."
   （売行き急増 → `DemandSurge`)
2. **Logistics — state the constraint.** "The allocation at the DC is
   committed B2B stock. We cannot release all of it."
   （引当 → `AllocatedQuantity`)
3. **Manufacturer — set a condition.** "Production can be expedited, but it
   will not take effect immediately. Releasing allocation up to 300 units
   keeps B2B due dates intact. That is the condition."
   （生産前倒し → `ProductionExpedite`)
4. **Retailer — accept the condition and agree.** "We accept 300 units
   released plus priority allocation. We will also raise the shelf cap for
   3 days to absorb it." （棚上限 → `ShelfCapacity`)
5. **Logistics — agree.** "Releasing 300 units to retail and switching to
   priority allocation." （引当解放 → `PriorityAllocation`)

The consensus is **conditional**: the manufacturer's cap (release at most
300 units, so B2B due dates hold) is part of the agreement, as is the
retailer's own commitment (shelf cap raised for the 3-day window).

## Decision lineage

| Stage | Record |
|---|---|
| Snapshot | `DemandSurge(x3.0, 3d)` in one retail area; store stock ≈ 1 day at the surge pace; the paired DC's stock largely allocated to B2B |
| Execution | 300 allocated units released to available at the paired DC (or fewer, if less is allocated); priority allocation to the surging area; shelf capacity raised (+600) for 3 days |
| Evaluation | The surge window ends after 3 days and the shelf capacity reverts; the release was bounded by the recorded condition, so B2B due dates were not traded away for the surge |

## What this example is — and is not

- The dialogue in the simulator is a **scripted playback**: the wording and
  the conditions are fixed per event type, while the quantities come from
  the live simulation state. On consensus, the agreed countermeasure is
  **executed for real** against that state (allocation is released, the
  shelf cap changes). It demonstrates translation and consensus recording,
  not agent inference.

The machine-readable record of this scenario is in
[`demand-surge.yaml`](demand-surge.yaml).
