
import pytest

from core.section_extraction.section_extractor import extract_sections


def test_extract_standard_sections():

    text = """
    Anshuman Singh

    EDUCATION
    B.Tech Computer Science

    SKILLS
    Python, Java, SQL

    PROJECTS
    Resume Intelligence Platform
    """

    result = extract_sections(text)

    assert result["education"] == "B.Tech Computer Science"
    assert result["skills"] == "Python, Java, SQL"
    assert result["projects"] == "Resume Intelligence Platform"
    assert result["other"] == "Anshuman Singh"


def test_extract_alternative_headings():

    text = """
    PROFESSIONAL EXPERIENCE
    Machine Learning Intern

    ACADEMIC BACKGROUND
    B.Tech Computer Science
    """

    result = extract_sections(text)

    assert result["experience"] == "Machine Learning Intern"
    assert result["education"] == "B.Tech Computer Science"


def test_inline_headings():

    text = """
    Skills: Python, SQL
    Education: B.Tech Computer Science
    """

    result = extract_sections(text)

    assert result["skills"] == "Python, SQL"
    assert result["education"] == "B.Tech Computer Science"


def test_numbered_headings():

    text = """
    1. EDUCATION
    B.Tech Computer Science
    """

    result = extract_sections(text)

    assert result["education"] == "B.Tech Computer Science"


def test_empty_resume():

    result = extract_sections("")

    assert result["skills"] == ""
    assert result["education"] == ""
    assert result["experience"] == ""


def test_invalid_input():

    with pytest.raises(TypeError):
        extract_sections(123)
