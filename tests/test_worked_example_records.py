"""Structural checks for the worked-example coordination records.

The records under ``examples/*-coordination/`` are illustrative examples,
not Canonical Truth. What CI can and should guarantee is that they stay
well-formed and honestly labelled:

* every record carries the full structure (scenario, participants,
  vocabulary mappings, coordination steps, consensus, decision lineage);
* every coordination step uses a canonical name that the record's own
  vocabulary mapping defines, spoken by one of its participants;
* every canonical name is labelled either as a governed concept - in
  which case it must exist in ``ontology/entities.yaml`` - or as an
  example-level proposal. A name may not silently claim governed status.
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
EXAMPLES = ROOT / "examples"
ENTITIES = ROOT / "ontology" / "entities.yaml"

RECORDS = sorted(EXAMPLES.glob("*-coordination/*.yaml"))


def _load(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _governed_concepts() -> set[str]:
    data = _load(ENTITIES)
    return set(data.get("entities", data).keys())


def test_worked_example_records_exist() -> None:
    assert len(RECORDS) >= 4, "expected at least the four coordination records"


def test_each_record_has_a_readme() -> None:
    for record in RECORDS:
        assert (record.parent / "README.md").is_file(), record.parent


def test_record_structure() -> None:
    for path in RECORDS:
        record = _load(path)
        assert record["ontology"] == "scm-ontology", path
        assert record["version"], path
        assert record["fixture"], path

        scenario = record["scenario"]
        assert scenario["id"] and scenario["name"], path

        participants = record["participants"]
        assert len(participants) >= 3, path
        participant_ids = {p["id"] for p in participants}

        mappings = record["vocabulary_mappings"]
        assert mappings, path
        canonical_names = set()
        for mapping in mappings:
            assert mapping["speaker"] in participant_ids, (path, mapping)
            assert mapping["local_term"], (path, mapping)
            assert mapping["canonical"], (path, mapping)
            assert mapping["canonical_status"], (path, mapping)
            assert mapping["meaning"], (path, mapping)
            canonical_names.add(mapping["canonical"])

        for step in record["coordination"]:
            assert step["speaker"] in participant_ids, (path, step)
            assert step["canonical"] in canonical_names, (path, step)

        assert record["consensus"]["outcome"], path

        stages = [entry["stage"] for entry in record["decision_lineage"]]
        assert stages == ["snapshot", "execution", "evaluation"], path


def test_canonical_status_labels_are_honest() -> None:
    governed = _governed_concepts()
    for path in RECORDS:
        for mapping in _load(path)["vocabulary_mappings"]:
            status = mapping["canonical_status"]
            if "governed" in status:
                assert mapping["canonical"] in governed, (path, mapping)
            else:
                assert "example-level proposal" in status, (path, mapping)
