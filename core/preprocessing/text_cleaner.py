
import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Clean extracted resume text while preserving
    meaningful technical information.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        return ""

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Normalize Windows and old Mac line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove null bytes
    text = text.replace("\x00", "")

    # Replace tabs with spaces
    text = text.replace("\t", " ")

    # Remove unnecessary spaces within lines
    lines = []

    for line in text.split("\n"):
        line = re.sub(r"[ ]+", " ", line)
        line = line.strip()

        lines.append(line)

    # Preserve paragraph boundaries but remove
    # excessive blank lines
    text = "\n".join(lines)

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
