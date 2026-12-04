# Examples

Reference material for understanding and running the canonical SCM model.
All identifiers and values in these examples are synthetic.

## Worked examples — cross-company coordination

End-to-end records of three companies (manufacturer, logistics operator,
retailer) negotiating a supply-chain event in their own local vocabulary,
translated through canonical forms, and reaching a recorded, conditional
consensus. Lifted from the
[Playground simulator](https://miumigy.github.io/scm-ontology/playground/);
each has a README and a machine-readable YAML record, and the records are
structure-checked by `tests/test_worked_example_records.py`.

| Example | What happens |
|---|---|
| [inventory-dispute-coordination](inventory-dispute-coordination/) | A cycle count finds book and physical stock 200 units apart; the difference is held as disputed — never silently absorbed — while a cross-dock cover is agreed |
| [shipment-delay-coordination](shipment-delay-coordination/) | A plant-to-DC shipment slips 1 day; a reroute from the other plant is agreed, capped by shared vehicle capacity |
| [demand-surge-coordination](demand-surge-coordination/) | Demand jumps to 3.0× for 3 days; B2B allocation is released only up to a negotiated cap so due dates hold |
| [quality-hold-coordination](quality-hold-coordination/) | 600 units are held for a lot check; the companies first agree, via the canonical lot identity, that it is the same lot, then cover the gap |

## Reference fixtures and mappings

| Example | Contents |
|---|---|
| [automotive](automotive/) | Synthetic automotive vertical slice — demand, BOM/material dependency, supplier, plant, warehouse, lanes, shipment, inventory and a supplier-delay event — for validating the canonical model |
| [canonical-scm](canonical-scm/) | Core canonical fixture: concepts, relationships, identifiers, provenance and state examples |
| [canonical-graph](canonical-graph/) | A canonical SCM graph instance: entities and relationships expressed directly in canonical form |
| [causal-graph](causal-graph/) | A small causal graph (worlds, nodes, edges) for reasoning about causes over supply-chain states |
| [enterprise-mapping](enterprise-mapping/) | How ERP/WMS/TMS source examples map into the canonical model, keeping planned and actual values separate |
| [external-framework-mapping](external-framework-mapping/) | Crosswalks between external framework terms and canonical concepts |
| [metric-kpi-graph](metric-kpi-graph/) | Metrics and KPIs as a graph: definitions linked to the quantities they measure |
| [plan-actual-epistemic](plan-actual-epistemic/) | Plan vs actual assertions with their epistemic status, including explicit non-equivalences |
| [planning-mapping](planning-mapping/) | S&OP / PSI planning terms mapped to canonical concepts (baseline scenario) |
| [provenance-graph](provenance-graph/) | A provenance graph fixture: where each fact came from, recorded with the fact |
| [reference-canonicalization](reference-canonicalization/) | The reference pipeline for canonicalizing source-system labels before any governed Canonical Truth write — non-authoritative by design — with assertion sets and an end-to-end SCM example |
| [scenario-counterfactual](scenario-counterfactual/) | One scenario (capacity reduction) in actual and counterfactual variants, with the invariants that must hold in both |
| [temporal-graph](temporal-graph/) | A temporal graph fixture: nodes, events and edges over time |

## Runnable demo

- [primary_launch_demo.py](primary_launch_demo.py) — the human-readable
  Primary Launch demo: `PYTHONPATH=src python examples/primary_launch_demo.py`
