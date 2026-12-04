
import pytest

from ml_engine.skill_extractor import extract_skills_from_text


def test_extract_python():
    result = extract_skills_from_text(
        "I have experience with Python programming."
    )

    assert "Python" in result


def test_extract_multiple_skills():
    result = extract_skills_from_text(
        "Used Python, Pandas, NumPy and SQL."
    )

    assert "Python" in result
    assert "Pandas" in result
    assert "NumPy" in result
    assert "SQL" in result


def test_extract_skill_aliases():
    result = extract_skills_from_text(
        "Experience with ML and sklearn."
    )

    assert "Machine Learning" in result
    assert "Scikit-learn" in result


def test_case_insensitive_extraction():
    result = extract_skills_from_text(
        "PYTHON, PANDAS AND NUMPY"
    )

    assert "Python" in result
    assert "Pandas" in result
    assert "NumPy" in result


def test_duplicate_skills_removed():
    result = extract_skills_from_text(
        "Python developer. Worked with Python and PYTHON."
    )

    assert result.count("Python") == 1


def test_unknown_words_not_extracted():
    result = extract_skills_from_text(
        "I enjoy teamwork and xyzrandomword."
    )

    # Many soft skills are now recognized (communication, leadership, etc.)
    # but "teamwork" and "xyzrandomword" are not in vocabulary
    assert "Teamwork" not in result
    assert "Xyzrandomword" not in result


def test_empty_text():
    assert extract_skills_from_text("") == []


def test_whitespace_text():
    assert extract_skills_from_text("   ") == []


def test_invalid_input():
    with pytest.raises(TypeError):
        extract_skills_from_text(123)


def test_nodejs_extraction():
    result = extract_skills_from_text(
        "Built backend applications using Node.js."
    )

    assert "Node.js" in result

