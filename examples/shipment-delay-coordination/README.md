# Worked example — shipment delay coordination

A worked example of cross-company coordination through the canonical layer,
taken from the SCM Ontology Playground simulator
([live demo](https://miumigy.github.io/scm-ontology/playground/)).
See also the companion examples:
[inventory dispute](../inventory-dispute-coordination/),
[demand surge](../demand-surge-coordination/),
[quality hold](../quality-hold-coordination/).

Three companies — a manufacturer, a logistics operator (3PL) and a retailer —
each keep their own local vocabulary. Every term in the negotiation is
translated through a canonical form, so the companies agree on the *meaning*
without giving up their own words or IDs.

All identifiers and values are synthetic. Quantities are read from the
simulator's live state at run time.

## Scenario

A shipment from one of the manufacturer's plants to a distribution centre is
delayed: arrival slips by **1 day**. The affected DC's available stock covers
only a few days at the current pace, and replenishment runs thin until the
delayed shipment lands.

## Vocabulary mapping

| Speaker | Local term | Canonical form | Shared meaning |
|---|---|---|---|
| Logistics | 配車遅延 | `ShipmentDelayed` | A shipment arriving later than planned |
| Retailer | 棚カバー日数 | `CoverageDays` | How many days the current pace can be sustained |
| Manufacturer | 出荷可能数 | `AvailableQuantity` | Quantity that can ship now |
| Logistics | 配車枠 | `CapacityConstraint` | A cap on what can be carried |
| Retailer | 棚在庫 | `ShelfInventory` | Stock on store shelves |
| Manufacturer | 生産残 | `OnOrderQuantity` | Ordered quantity not yet produced |

None of these canonical names is a governed concept in the canonical
ontology registry today; they are example-level proposals, introduced to
show how such a mapping would be recorded. (A runtime utility class named
`CapacityConstraint` exists in `src/`, but it is not the canonical concept.)
Nothing in this example mutates the canonical model — it is an illustrative
record, not Canonical Truth.

## Coordination flow

1. **Logistics — detect & share.** "Detected a delivery delay. The
   plant → DC shipment arrives +1 day. Sharing with all companies in
   canonical form." （配車遅延 → `ShipmentDelayed`)
2. **Retailer — state the impact.** "In our shelf-coverage terms, the DC
   has about N days of available stock. Replenishment will run thin until
   the delayed shipment arrives." （棚カバー日数 → `CoverageDays`)
3. **Manufacturer — propose a countermeasure.** "We propose a reroute from
   our other plant, within our shippable quantity, at that lane's lead
   time." （出荷可能数 → `AvailableQuantity`)
4. **Logistics — agree, with a condition.** "We can arrange the vehicle.
   It competes with other loads on the same truck, so the condition is a
   cap on the rerouted quantity." （配車枠 → `CapacityConstraint`)
5. **Retailer — agree.** "With that arrival, the shelves hold."
   （棚在庫 → `ShelfInventory`)
6. **Manufacturer — agree.** "Confirmed at the conditioned quantity."
   （生産残 → `OnOrderQuantity`)

The consensus is **conditional**: the reroute quantity is capped
(min(delayed quantity, 700 units) in the simulator) because vehicle
capacity is shared with other loads. The cap is part of the agreement and
is recorded with it.

## Decision lineage

| Stage | Record |
|---|---|
| Snapshot | `ShipmentDelayed` on the plant → DC lane; arrival +1 day; DC cover ≈ N days at the current pace |
| Execution | Reroute shipment arranged from the other plant at the conditioned quantity, with that lane's lead time (2–5 days); the delayed shipment continues and arrives 1 day late |
| Evaluation | Observed through arrivals: the rerouted shipment lands after its lead time and the delayed shipment lands 1 day late; DC cover recovers. The simulator has no separate resolution event for this case, so the lineage closes on observed arrivals rather than a resolution record |

## What this example is — and is not

- The dialogue in the simulator is a **scripted playback**: the wording and
  the conditions are fixed per event type, while the quantities come from
  the live simulation state. On consensus, the agreed countermeasure is
  **executed for real** against that state (a new shipment is created).
  It demonstrates translation and consensus recording, not agent inference.

The machine-readable record of this scenario is in
[`shipment-delay.yaml`](shipment-delay.yaml).
