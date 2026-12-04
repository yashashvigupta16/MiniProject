
import pytest

from ml_engine.skill_matcher import match_skills


def test_all_required_skills_match():

    result = match_skills(
        ["Python", "SQL", "Docker"],
        ["Python", "SQL"]
    )

    assert result["required_matched"] == ["Python", "SQL"]
    assert result["required_missing"] == []
    assert result["required_coverage"] == 100.0


def test_some_required_skills_missing():

    result = match_skills(
        ["Python", "SQL"],
        ["Python", "Machine Learning", "SQL", "Docker"]
    )

    assert result["required_matched"] == ["Python", "SQL"]
    assert result["required_missing"] == [
        "Machine Learning", "Docker"
    ]
    assert result["required_coverage"] == 50.0


def test_no_required_skills_match():

    result = match_skills(
        ["Java"],
        ["Python", "SQL"]
    )

    assert result["required_matched"] == []
    assert result["required_missing"] == ["Python", "SQL"]
    assert result["required_coverage"] == 0.0


def test_preferred_skills_matching():

    result = match_skills(
        ["Python", "Docker"],
        ["Python"],
        ["Docker", "AWS"]
    )

    assert result["preferred_matched"] == ["Docker"]
    assert result["preferred_missing"] == ["AWS"]
    assert result["preferred_coverage"] == 50.0


def test_skill_alias_matching():

    result = match_skills(
        ["Py", "ML", "sklearn"],
        ["Python", "Machine Learning", "Scikit-learn"]
    )

    assert result["required_coverage"] == 100.0


def test_duplicate_skills_are_removed():

    result = match_skills(
        ["Python", "Py", "PYTHON"],
        ["Python", "Python"]
    )

    assert result["required_matched"] == ["Python"]
    assert result["required_coverage"] == 100.0


def test_additional_resume_skills():

    result = match_skills(
        ["Python", "SQL", "Docker"],
        ["Python"]
    )

    assert result["additional_resume_skills"] == [
        "SQL", "Docker"
    ]


def test_empty_resume_skills():

    result = match_skills(
        [],
        ["Python", "SQL"]
    )

    assert result["required_coverage"] == 0.0
    assert result["required_missing"] == ["Python", "SQL"]


def test_empty_job_requirements():

    result = match_skills(
        ["Python", "SQL"],
        []
    )

    assert result["required_coverage"] == 0.0
    assert result["required_missing"] == []


def test_case_insensitive_matching():

    result = match_skills(
        ["PYTHON", "sql"],
        ["Python", "SQL"]
    )

    assert result["required_coverage"] == 100.0


def test_invalid_resume_input():

    with pytest.raises(TypeError):
        match_skills("Python", ["Python"])


def test_invalid_required_input():

    with pytest.raises(TypeError):
        match_skills(["Python"], "Python")


def test_invalid_preferred_input():

    with pytest.raises(TypeError):
        match_skills(["Python"], ["Python"], "Docker")

