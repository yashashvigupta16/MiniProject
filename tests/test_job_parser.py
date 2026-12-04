
import pytest

from core.parser.job_parser import parse_job_description


SAMPLE_JD = """
Job Title: Machine Learning Engineer

Required Skills:
Python, Machine Learning, SQL, Pandas

Preferred Skills:
PyTorch, TensorFlow, Docker

Education: Bachelor's degree in Computer Science

Experience: 1-2 years of relevant experience

Responsibilities:
Build machine learning models.
Process and analyze data.
"""


def test_job_title_extraction():
    result = parse_job_description(SAMPLE_JD)

    assert result["job_title"] == "Machine Learning Engineer"


def test_required_skills():
    result = parse_job_description(SAMPLE_JD)

    assert "Python" in result["required_skills"]
    assert "Machine Learning" in result["required_skills"]
    assert "SQL" in result["required_skills"]


def test_preferred_skills():
    result = parse_job_description(SAMPLE_JD)

    assert "PyTorch" in result["preferred_skills"]
    assert "TensorFlow" in result["preferred_skills"]


def test_education_extraction():
    result = parse_job_description(SAMPLE_JD)

    assert "Computer Science" in result["education"]


def test_experience_extraction():
    result = parse_job_description(SAMPLE_JD)

    assert "1-2 years" in result["experience"]


def test_responsibilities_extraction():
    result = parse_job_description(SAMPLE_JD)

    assert "Build machine learning models." in result["responsibilities"]


def test_empty_job_description():
    with pytest.raises(ValueError):
        parse_job_description("")


def test_invalid_input():
    with pytest.raises(TypeError):
        parse_job_description(123)


def test_preferred_skills_do_not_contain_education():
    result = parse_job_description(SAMPLE_JD)

    assert "Bachelor's degree in Computer Science" not in result["preferred_skills"]


def test_preferred_skills_do_not_contain_experience():
    result = parse_job_description(SAMPLE_JD)

    assert "1-2 years of relevant experience" not in result["preferred_skills"]


def test_required_skills_do_not_contain_preferred_skills():
    result = parse_job_description(SAMPLE_JD)

    assert "PyTorch" not in result["required_skills"]
    assert "TensorFlow" not in result["required_skills"]


def test_inline_required_skills():
    jd = """
    Job Title: Python Developer
    Required Skills: Python, SQL, Django
    Preferred Skills: Docker, AWS
    """

    result = parse_job_description(jd)

    assert result["required_skills"] == ["Python", "SQL", "Django"]


def test_inline_preferred_skills():
    jd = """
    Required Skills: Python, SQL
    Preferred Skills: Docker, AWS
    """

    result = parse_job_description(jd)

    assert result["preferred_skills"] == ["Docker", "AWS"]


def test_responsibilities_stop_at_education():
    jd = """
    Responsibilities:
    Develop machine learning models.
    Analyze datasets.

    Education: Bachelor's degree
    """

    result = parse_job_description(jd)

    assert "Develop machine learning models." in result["responsibilities"]
    assert "Education" not in result["responsibilities"]


def test_unstructured_vocabulary_not_shadowed():
    from core.parser import job_parser
    from ml_engine.skill_vocabulary import CANONICAL_SKILLS

    assert job_parser.UNSTRUCTURED_SKILL_VOCABULARY == CANONICAL_SKILLS
    assert len(job_parser.UNSTRUCTURED_SKILL_VOCABULARY) > 600


def test_unstructured_jd_extracts_full_vocabulary_and_aliases():
    jd = (
        "We are hiring a Software Engineer proficient in FastAPI, React, "
        "TypeScript, and postgres. Experience with Docker and k8s is nice to have."
    )

    result = parse_job_description(jd)

    assert "FastAPI" in result["required_skills"]
    assert "React" in result["required_skills"]
    assert "TypeScript" in result["required_skills"]
    assert "PostgreSQL" in result["required_skills"]
    assert "Docker" in result["preferred_skills"]
    assert "Kubernetes" in result["preferred_skills"]

