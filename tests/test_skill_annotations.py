
import json
from pathlib import Path

from jsonschema import validate


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = (
    PROJECT_ROOT / "data" / "schemas" /
    "skill_annotation.schema.json"
)

DATA_PATH = (
    PROJECT_ROOT / "data" / "annotations" /
    "skill_annotations.jsonl"
)


def load_schema():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def load_annotation_records():
    records = []

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def test_annotation_records_exist():
    records = load_annotation_records()

    assert len(records) >= 1


def test_annotations_follow_schema():
    schema = load_schema()
    records = load_annotation_records()

    for record in records:
        validate(instance=record, schema=schema)


def test_entity_offsets_are_valid():
    records = load_annotation_records()

    for record in records:
        text = record["text"]

        for entity in record["entities"]:
            start = entity["start"]
            end = entity["end"]

            assert 0 <= start < end <= len(text)


def test_entity_text_is_not_empty():
    records = load_annotation_records()

    for record in records:
        text = record["text"]

        for entity in record["entities"]:
            extracted_text = text[
                entity["start"]:entity["end"]
            ]

            assert extracted_text.strip() != ""


def test_entity_spans_do_not_overlap():
    records = load_annotation_records()

    for record in records:
        entities = sorted(
            record["entities"],
            key=lambda entity: entity["start"]
        )

        for i in range(len(entities) - 1):
            assert entities[i]["end"] <= entities[i + 1]["start"]


def test_all_entities_have_skill_label():
    records = load_annotation_records()

    for record in records:
        for entity in record["entities"]:
            assert entity["label"] == "SKILL"

