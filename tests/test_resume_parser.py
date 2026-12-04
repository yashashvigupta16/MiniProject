
from io import BytesIO

import pymupdf
import pytest
from docx import Document

from core.parser.resume_parser import parse_resume
from core.parser.exceptions import (
    InvalidFileError,
    EmptyResumeError,
    OCRRequiredError
)


def create_test_pdf():
    """Create a sample PDF in memory."""

    pdf = pymupdf.open()
    page = pdf.new_page()

    page.insert_text(
        (50, 50),
        "Anshuman Singh\n"
        "Python, Machine Learning, SQL\n"
        "Education: B.Tech Computer Science\n"
        "Experience: Machine Learning Intern"
    )

    pdf_bytes = pdf.tobytes()
    pdf.close()

    return pdf_bytes


def create_test_docx():
    """Create a sample DOCX in memory."""

    document = Document()

    document.add_heading("Anshuman Singh", level=1)
    document.add_paragraph("Skills: Python, Machine Learning, SQL")
    document.add_paragraph("Education: B.Tech Computer Science")

    table = document.add_table(rows=1, cols=2)
    table.rows[0].cells[0].text = "Project"
    table.rows[0].cells[1].text = "Resume Intelligence Platform"

    buffer = BytesIO()
    document.save(buffer)

    return buffer.getvalue()


def test_valid_pdf():
    result = parse_resume(create_test_pdf(), "test.pdf")

    assert result["status"] == "success"
    assert result["file_type"] == "pdf"
    assert "Python" in result["raw_text"]
    assert result["metadata"]["page_count"] == 1


def test_valid_docx():
    result = parse_resume(create_test_docx(), "test.docx")

    assert result["status"] == "success"
    assert result["file_type"] == "docx"
    assert "Machine Learning" in result["raw_text"]
    assert "Resume Intelligence Platform" in result["raw_text"]


def test_unsupported_file():
    with pytest.raises(InvalidFileError):
        parse_resume(b"some content", "test.txt")


def test_empty_file():
    with pytest.raises(EmptyResumeError):
        parse_resume(b"", "test.pdf")


def test_invalid_pdf():
    with pytest.raises(InvalidFileError):
        parse_resume(b"not a pdf", "test.pdf")


def test_scanned_or_image_only_pdf():
    pdf = pymupdf.open()
    pdf.new_page()

    pdf_bytes = pdf.tobytes()
    pdf.close()

    with pytest.raises(OCRRequiredError):
        parse_resume(pdf_bytes, "scanned.pdf")


def test_parser_returns_cleaned_text():
    result = parse_resume(create_test_pdf(), "test.pdf")

    assert "raw_text" in result
    assert "cleaned_text" in result

    assert result["cleaned_text"].strip() != ""
    assert "Python" in result["cleaned_text"]

    assert (
        result["metadata"]["cleaned_character_count"]
        == len(result["cleaned_text"])
    )