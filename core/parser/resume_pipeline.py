
from core.parser.resume_parser import parse_resume
from core.section_extraction.section_extractor import extract_sections


def process_resume(file_bytes: bytes, filename: str) -> dict:
    """
    Complete resume processing pipeline.

    1. Parse PDF/DOCX
    2. Extract raw text
    3. Clean extracted text
    4. Identify resume sections
    5. Return structured resume data
    """

    # Step 1: Parse the document
    parsed_data = parse_resume(file_bytes, filename)

    # Step 2: Get cleaned text
    cleaned_text = parsed_data["cleaned_text"]

    # Step 3: Extract resume sections
    sections = extract_sections(cleaned_text)

    # Step 4: Build final structured output
    result = {
        "filename": parsed_data["filename"],
        "file_type": parsed_data["file_type"],
        "raw_text": parsed_data["raw_text"],
        "cleaned_text": cleaned_text,
        "sections": sections,
        "metadata": parsed_data["metadata"],
        "status": "success"
    }

    return result
