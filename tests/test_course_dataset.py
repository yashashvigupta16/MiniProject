
import json
from pathlib import Path

from jsonschema import validate, FormatChecker


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = (
    PROJECT_ROOT / "data" / "schemas" / "course.schema.json"
)

DATA_PATH = (
    PROJECT_ROOT / "data" / "samples" / "courses.jsonl"
)


def load_schema():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def load_courses():
    courses = []

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                courses.append(json.loads(line))

    return courses


def test_course_records_exist():
    courses = load_courses()

    assert len(courses) >= 1


def test_courses_follow_schema():
    schema = load_schema()
    courses = load_courses()

    for course in courses:
        validate(
            instance=course,
            schema=schema,
            format_checker=FormatChecker()
        )


def test_course_ids_are_unique():
    courses = load_courses()

    course_ids = [
        course["course_id"]
        for course in courses
    ]

    assert len(course_ids) == len(set(course_ids))


def test_course_skills_are_not_empty():
    courses = load_courses()

    for course in courses:
        assert len(course["skills"]) > 0


def test_course_levels_are_valid():
    courses = load_courses()

    valid_levels = [
        "Beginner",
        "Intermediate",
        "Advanced",
        "All Levels"
    ]

    for course in courses:
        assert course["level"] in valid_levels

