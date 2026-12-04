
import json
from pathlib import Path

from jsonschema import validate
from jsonschema.exceptions import ValidationError


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = (
    PROJECT_ROOT / "data" / "schemas" / "relevance.schema.json"
)

DATA_PATH = (
    PROJECT_ROOT / "data" / "samples" / "resume_job_relevance.jsonl"
)


def load_schema():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def load_relevance_records():
    records = []

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def test_relevance_records_exist():
    records = load_relevance_records()

    assert len(records) >= 1


def test_relevance_records_follow_schema():
    schema = load_schema()
    records = load_relevance_records()

    for record in records:
        validate(instance=record, schema=schema)


def test_relevance_labels_are_valid():
    records = load_relevance_records()

    for record in records:
        assert record["relevance_label"] in [0, 1, 2, 3]


def test_resume_job_pairs_are_unique():
    records = load_relevance_records()

    pairs = [
        (record["job_id"], record["resume_id"])
        for record in records
    ]

    assert len(pairs) == len(set(pairs))


def test_each_job_has_multiple_resume_comparisons():
    records = load_relevance_records()

    job_resume_counts = {}

    for record in records:
        job_id = record["job_id"]

        job_resume_counts[job_id] = (
            job_resume_counts.get(job_id, 0) + 1
        )

    for count in job_resume_counts.values():
        assert count >= 2

