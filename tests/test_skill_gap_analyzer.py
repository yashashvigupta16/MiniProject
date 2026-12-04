
import pytest

from ml_engine.skill_gap_analyzer import analyze_skill_gaps


def test_missing_required_skills():
    result = analyze_skill_gaps(
        resume_skills=["Python", "Pandas"],
        required_skills=["Python", "Pandas", "Docker"]
    )

    assert result["missing_required_skills"] == ["Docker"]
    assert result["total_missing_skills"] == 1


def test_missing_preferred_skills():
    result = analyze_skill_gaps(
        resume_skills=["Python"],
        required_skills=["Python"],
        preferred_skills=["Docker", "TensorFlow"]
    )

    assert result["missing_preferred_skills"] == [
        "Docker", "TensorFlow"
    ]


def test_all_skills_present():
    result = analyze_skill_gaps(
        resume_skills=["Python", "Pandas", "Docker"],
        required_skills=["Python", "Pandas"],
        preferred_skills=["Docker"]
    )

    assert result["all_missing_skills"] == []
    assert result["total_missing_skills"] == 0


def test_skill_normalization():
    result = analyze_skill_gaps(
        resume_skills=["py", "ML"],
        required_skills=["Python", "Machine Learning"]
    )

    assert result["missing_required_skills"] == []


def test_case_insensitive_matching():
    result = analyze_skill_gaps(
        resume_skills=["PYTHON", "PANDAS"],
        required_skills=["Python", "Pandas"]
    )

    assert result["all_missing_skills"] == []


def test_duplicate_skills_are_removed():
    result = analyze_skill_gaps(
        resume_skills=["Python", "Python"],
        required_skills=["Python", "Docker", "Docker"],
        preferred_skills=["Docker", "TensorFlow"]
    )

    assert result["missing_required_skills"] == ["Docker"]
    assert result["missing_preferred_skills"] == ["Docker", "TensorFlow"]
    assert result["all_missing_skills"] == ["Docker", "TensorFlow"]


def test_empty_resume_skills():
    result = analyze_skill_gaps(
        resume_skills=[],
        required_skills=["Python", "Docker"]
    )

    assert result["missing_required_skills"] == [
        "Python", "Docker"
    ]


def test_empty_job_requirements():
    result = analyze_skill_gaps(
        resume_skills=["Python"],
        required_skills=[]
    )

    assert result["all_missing_skills"] == []
    assert result["total_missing_skills"] == 0


def test_invalid_resume_skills():
    with pytest.raises(TypeError):
        analyze_skill_gaps(
            resume_skills="Python",
            required_skills=["Python"]
        )


def test_invalid_required_skills():
    with pytest.raises(TypeError):
        analyze_skill_gaps(
            resume_skills=["Python"],
            required_skills="Python"
        )


def test_invalid_preferred_skills():
    with pytest.raises(TypeError):
        analyze_skill_gaps(
            resume_skills=["Python"],
            required_skills=["Python"],
            preferred_skills="Docker"
        )
