
import pytest

from ml_engine.resume_job_analyzer import ResumeJobAnalyzer


@pytest.fixture(scope="module")
def analyzer():
    return ResumeJobAnalyzer()


@pytest.fixture
def sample_resume():
    return """
    Professional Summary:
    AI/ML enthusiast with experience in Python and data analysis.

    Technical Skills:
    Python, Machine Learning, Pandas, NumPy, SQL

    Projects:
    Developed predictive machine learning models using Python.
    Performed data analysis using Pandas and NumPy.
    """


@pytest.fixture
def sample_job():
    return """
    Job Title: AI/ML Intern

    Required Skills: Python, Machine Learning, Pandas

    Preferred Skills: SQL, Docker

    Experience: Entry Level
    """


def test_analyzer_returns_expected_keys(
    analyzer, sample_resume, sample_job
):
    result = analyzer.analyze(sample_resume, sample_job)

    assert "resume_skills" in result
    assert "job_title" in result
    assert "skill_analysis" in result
    assert "semantic_analysis" in result


def test_resume_skills_are_extracted(
    analyzer, sample_resume, sample_job
):
    result = analyzer.analyze(sample_resume, sample_job)

    assert "Python" in result["resume_skills"]
    assert "Machine Learning" in result["resume_skills"]


def test_job_title_is_extracted(
    analyzer, sample_resume, sample_job
):
    result = analyzer.analyze(sample_resume, sample_job)

    assert result["job_title"] == "AI/ML Intern"


def test_skill_analysis_contains_coverage(
    analyzer, sample_resume, sample_job
):
    result = analyzer.analyze(sample_resume, sample_job)

    skill_analysis = result["skill_analysis"]

    assert "required_coverage" in skill_analysis
    assert "preferred_coverage" in skill_analysis


def test_semantic_analysis_returns_similarity(
    analyzer, sample_resume, sample_job
):
    result = analyzer.analyze(sample_resume, sample_job)

    assert "cosine_similarity" in result["semantic_analysis"]


def test_empty_resume_raises_error(analyzer, sample_job):
    with pytest.raises(ValueError):
        analyzer.analyze("", sample_job)


def test_empty_job_description_raises_error(
    analyzer, sample_resume
):
    with pytest.raises(ValueError):
        analyzer.analyze(sample_resume, "")


def test_invalid_resume_type_raises_error(analyzer, sample_job):
    with pytest.raises(TypeError):
        analyzer.analyze(123, sample_job)


def test_invalid_job_description_type_raises_error(
    analyzer, sample_resume
):
    with pytest.raises(TypeError):
        analyzer.analyze(sample_resume, 123)
