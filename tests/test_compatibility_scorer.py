
import pytest

from ml_engine.compatibility_scorer import calculate_compatibility_score


@pytest.fixture
def sample_skill_analysis():
    return {
        "required_coverage": 100.0,
        "preferred_coverage": 33.33
    }


@pytest.fixture
def sample_semantic_analysis():
    return {
        "cosine_similarity": 0.6619
    }


def test_calculate_compatibility_score(
    sample_skill_analysis,
    sample_semantic_analysis
):
    result = calculate_compatibility_score(
        sample_skill_analysis,
        sample_semantic_analysis
    )

    assert result["compatibility_score"] == 76.52


def test_component_scores_are_returned(
    sample_skill_analysis,
    sample_semantic_analysis
):
    result = calculate_compatibility_score(
        sample_skill_analysis,
        sample_semantic_analysis
    )

    assert result["component_scores"]["required_skills"] == 100.0
    assert result["component_scores"]["semantic_similarity"] == 66.19
    assert result["component_scores"]["preferred_skills"] == 33.33


def test_custom_weights(
    sample_skill_analysis,
    sample_semantic_analysis
):
    custom_weights = {
        "required_skills": 0.60,
        "semantic_similarity": 0.25,
        "preferred_skills": 0.15
    }

    result = calculate_compatibility_score(
        sample_skill_analysis,
        sample_semantic_analysis,
        custom_weights
    )

    assert result["weights"] == custom_weights


def test_invalid_weight_sum(
    sample_skill_analysis,
    sample_semantic_analysis
):
    invalid_weights = {
        "required_skills": 0.50,
        "semantic_similarity": 0.30,
        "preferred_skills": 0.10
    }

    with pytest.raises(ValueError):
        calculate_compatibility_score(
            sample_skill_analysis,
            sample_semantic_analysis,
            invalid_weights
        )


def test_negative_weight(
    sample_skill_analysis,
    sample_semantic_analysis
):
    invalid_weights = {
        "required_skills": -0.10,
        "semantic_similarity": 0.60,
        "preferred_skills": 0.50
    }

    with pytest.raises(ValueError):
        calculate_compatibility_score(
            sample_skill_analysis,
            sample_semantic_analysis,
            invalid_weights
        )


def test_semantic_similarity_out_of_range(
    sample_skill_analysis
):
    invalid_semantic_analysis = {
        "cosine_similarity": 1.5
    }

    with pytest.raises(ValueError):
        calculate_compatibility_score(
            sample_skill_analysis,
            invalid_semantic_analysis
        )


def test_required_coverage_out_of_range(
    sample_semantic_analysis
):
    invalid_skill_analysis = {
        "required_coverage": 120,
        "preferred_coverage": 30
    }

    with pytest.raises(ValueError):
        calculate_compatibility_score(
            invalid_skill_analysis,
            sample_semantic_analysis
        )


def test_zero_scores():
    skill_analysis = {
        "required_coverage": 0,
        "preferred_coverage": 0
    }

    semantic_analysis = {
        "cosine_similarity": 0
    }

    result = calculate_compatibility_score(
        skill_analysis,
        semantic_analysis
    )

    assert result["compatibility_score"] == 0.0
