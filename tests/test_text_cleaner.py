
import pytest

from core.preprocessing.text_cleaner import clean_text


def test_remove_extra_spaces():
    result = clean_text("Anshuman    Singh")

    assert result == "Anshuman Singh"


def test_preserve_new_lines():
    result = clean_text("Python\nMachine Learning")

    assert result == "Python\nMachine Learning"


def test_remove_excessive_blank_lines():
    result = clean_text("Python\n\n\n\nSQL")

    assert result == "Python\n\nSQL"


def test_preserve_technical_symbols():
    result = clean_text("C++ C# .NET Python 3.11")

    assert result == "C++ C# .NET Python 3.11"


def test_empty_text():
    assert clean_text("") == ""


def test_invalid_input():
    with pytest.raises(TypeError):
        clean_text(123)


def test_remove_tabs():
    result = clean_text("Python\t\tSQL")

    assert result == "Python SQL"
