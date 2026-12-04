
from io import BytesIO

import pymupdf
from docx import Document

from core.parser.resume_pipeline import process_resume


def create_pdf():
    pdf = pymupdf.open()
    page = pdf.new_page()

    page.insert_text(
        (50, 50),
        "Anshuman Singh\n"
        "EDUCATION\n"
        "B.Tech Computer Science\n"
        "SKILLS\n"
        "Python, Java, Machine Learning\n"
        "PROJECTS\n"
        "Resume Intelligence Platform"
    )

    content = pdf.tobytes()
    pdf.close()

    return content


def create_docx():
    document = Document()

    document.add_heading("Anshuman Singh", level=1)

    document.add_heading("Education", level=2)
    document.add_paragraph("B.Tech Computer Science")

    document.add_heading("Skills", level=2)
    document.add_paragraph("Python, Java, Machine Learning")

    document.add_heading("Projects", level=2)
    document.add_paragraph("Resume Intelligence Platform")

    buffer = BytesIO()
    document.save(buffer)

    return buffer.getvalue()


def test_complete_pdf_pipeline():
    result = process_resume(create_pdf(), "candidate.pdf")

    assert result["status"] == "success"
    assert result["file_type"] == "pdf"

    assert result["cleaned_text"] != ""

    assert "B.Tech Computer Science" in result["sections"]["education"]
    assert "Python" in result["sections"]["skills"]
    assert "Resume Intelligence Platform" in result["sections"]["projects"]


def test_complete_docx_pipeline():
    result = process_resume(create_docx(), "candidate.docx")

    assert result["status"] == "success"
    assert result["file_type"] == "docx"

    assert "B.Tech Computer Science" in result["sections"]["education"]
    assert "Python" in result["sections"]["skills"]
    assert "Resume Intelligence Platform" in result["sections"]["projects"]
