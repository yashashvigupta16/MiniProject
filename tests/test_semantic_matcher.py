
import pytest

from ml_engine.semantic_matcher import SemanticMatcher


@pytest.fixture(scope="module")
def matcher():
    return SemanticMatcher()


def test_semantic_matcher_returns_correct_keys(matcher):
    result = matcher.calculate_similarity(
        "I know Python and machine learning.",
        "We need a Python machine learning developer."
    )

    assert "cosine_similarity" in result


def test_similarity_is_numeric(matcher):
    result = matcher.calculate_similarity(
        "Python programming",
        "Python development"
    )

    assert isinstance(result["cosine_similarity"], float)


def test_similarity_is_within_valid_range(matcher):
    result = matcher.calculate_similarity(
        "Python machine learning",
        "Data science and machine learning"
    )

    assert -1.0 <= result["cosine_similarity"] <= 1.0


def test_identical_text_has_high_similarity(matcher):
    text = "I develop machine learning models using Python."

    result = matcher.calculate_similarity(text, text)

    assert result["cosine_similarity"] > 0.99


def test_empty_resume_raises_error(matcher):
    with pytest.raises(ValueError):
        matcher.calculate_similarity(
            "",
            "Python machine learning developer"
        )


def test_empty_job_description_raises_error(matcher):
    with pytest.raises(ValueError):
        matcher.calculate_similarity(
            "Python developer",
            ""
        )


def test_invalid_resume_type_raises_error(matcher):
    with pytest.raises(TypeError):
        matcher.calculate_similarity(
            123,
            "Python developer"
        )


def test_invalid_job_description_type_raises_error(matcher):
    with pytest.raises(TypeError):
        matcher.calculate_similarity(
            "Python developer",
            123
        )
