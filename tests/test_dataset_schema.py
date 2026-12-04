
import json
from pathlib import Path

from jsonschema import validate
from jsonschema.exceptions import ValidationError


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = PROJECT_ROOT / "data" / "schemas" / "resume.schema.json"

DATA_PATH = PROJECT_ROOT / "data" / "samples" / "resumes.jsonl"


def load_schema():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def load_resume_records():
    records = []

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def test_resume_records_exist():
    records = load_resume_records()

    assert len(records) >= 1


def test_resume_records_follow_schema():
    schema = load_schema()
    records = load_resume_records()

    for record in records:
        validate(instance=record, schema=schema)


def test_resume_ids_are_unique():
    records = load_resume_records()

    resume_ids = [
        record["resume_id"]
        for record in records
    ]

    assert len(resume_ids) == len(set(resume_ids))


def test_invalid_resume_record_is_rejected():
    schema = load_schema()

    invalid_record = {
        "resume_id": "RES003",
        "source": "sample"
    }

    try:
        validate(instance=invalid_record, schema=schema)
        assert False, "Invalid record should have been rejected."

    except ValidationError:
        assert True
