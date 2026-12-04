
import pytest

from ml_engine.skill_normalizer import (
    normalize_skill,
    normalize_skills
)


def test_python_alias():
    assert normalize_skill("Py") == "Python"


def test_machine_learning_alias():
    assert normalize_skill("ML") == "Machine Learning"


def test_sklearn_alias():
    assert normalize_skill("sklearn") == "Scikit-learn"


def test_excel_alias():
    assert normalize_skill("MS Excel") == "Microsoft Excel"


def test_case_insensitive_matching():
    assert normalize_skill("PYTHON") == "Python"


def test_unknown_skill_is_preserved():
    assert normalize_skill("Docker") == "Docker"


def test_empty_skill():
    assert normalize_skill("") == ""


def test_whitespace_handling():
    assert normalize_skill("  Python   Programming  ") == "Python"


def test_duplicate_removal():
    result = normalize_skills([
        "Python",
        "Py",
        "PYTHON",
        "ML"
    ])

    assert result == [
        "Python",
        "Machine Learning"
    ]


def test_empty_values_are_removed():
    result = normalize_skills([
        "Python",
        "",
        "   ",
        "ML"
    ])

    assert result == [
        "Python",
        "Machine Learning"
    ]


def test_unknown_skills_are_preserved():
    result = normalize_skills([
        "Docker",
        "Kubernetes"
    ])

    assert result == [
        "Docker",
        "Kubernetes"
    ]


def test_invalid_single_skill_input():
    with pytest.raises(TypeError):
        normalize_skill(123)


def test_invalid_skills_list_input():
    with pytest.raises(TypeError):
        normalize_skills("Python")


def test_whitespace_duplicate_removal():
    result = normalize_skills([
        "Python",
        "  Python  ",
        "PYTHON"
    ])

    assert result == ["Python"]
