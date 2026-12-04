from core.preprocessing.text_cleaner import clean_text
import pymupdf
from docx import Document
from io import BytesIO
from pathlib import Path

from core.parser.exceptions import (
    ResumeParsingError,
    InvalidFileError,
    EmptyResumeError,
    OCRRequiredError
)


MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


def validate_file(file_bytes: bytes, filename: str):
    """Validate file extension, size and file signature."""

    if not file_bytes:
        raise EmptyResumeError("Uploaded file is empty.")

    if len(file_bytes) > MAX_FILE_SIZE:
        raise InvalidFileError("File exceeds the 5 MB size limit.")

    extension = Path(filename).suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise InvalidFileError("Only PDF and DOCX files are supported.")

    if extension == ".pdf" and not file_bytes.startswith(b"%PDF-"):
        raise InvalidFileError("Invalid PDF file signature.")

    if extension == ".docx" and not file_bytes.startswith(b"PK"):
        raise InvalidFileError("Invalid DOCX file signature.")

    return extension


def extract_pdf_text(file_bytes: bytes):
    """Extract text and page count from a PDF."""

    try:
        document = pymupdf.open(
            stream=file_bytes,
            filetype="pdf"
        )

        if document.page_count == 0:
            raise EmptyResumeError("PDF contains no pages.")

        extracted_pages = []

        for page in document:
            extracted_pages.append(page.get_text("text", sort=True))

        page_count = document.page_count
        document.close()

        text = "\n".join(extracted_pages)

        if len(text.strip()) < 30:
            raise OCRRequiredError(
                "No meaningful selectable text found. "
                "This PDF may require OCR."
            )

        return text, page_count

    except ResumeParsingError:
        raise

    except Exception as error:
        raise InvalidFileError(
            f"Unable to read PDF: {error}"
        ) from error


def extract_docx_text(file_bytes: bytes):
    """Extract text from DOCX paragraphs and tables."""

    try:
        document = Document(BytesIO(file_bytes))

        extracted_text = []

        # Extract paragraphs
        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                extracted_text.append(paragraph.text)

        # Extract table contents
        for table in document.tables:
            for row in table.rows:
                row_text = [
                    cell.text.strip()
                    for cell in row.cells
                    if cell.text.strip()
                ]

                if row_text:
                    extracted_text.append(" | ".join(row_text))

        text = "\n".join(extracted_text)

        if not text.strip():
            raise EmptyResumeError(
                "DOCX document contains no readable text."
            )

        return text, 1

    except ResumeParsingError:
        raise

    except Exception as error:
        raise InvalidFileError(
            f"Unable to read DOCX: {error}"
        ) from error


def parse_resume(file_bytes: bytes, filename: str):
    """Parse a PDF or DOCX resume and return extracted information."""

    extension = validate_file(file_bytes, filename)

    if extension == ".pdf":
        raw_text, page_count = extract_pdf_text(file_bytes)

    else:
        raw_text, page_count = extract_docx_text(file_bytes)

    cleaned_text = clean_text(raw_text)

    return {
    "filename": filename,
    "file_type": extension[1:],
    "raw_text": raw_text,
    "cleaned_text": cleaned_text,
    "metadata": {
        "character_count": len(raw_text),
        "cleaned_character_count": len(cleaned_text),
        "page_count": page_count
    },
    "status": "success"
}
