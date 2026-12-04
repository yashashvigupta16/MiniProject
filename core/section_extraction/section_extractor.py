
import re


SECTION_ALIASES = {
    "summary": [
        "summary",
        "professional summary",
        "profile",
        "career objective",
        "objective",
        "about me"
    ],

    "skills": [
        "skills",
        "technical skills",
        "core skills",
        "key skills",
        "technical expertise"
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment history",
        "internships",
        "internship experience"
    ],

    "education": [
        "education",
        "academic background",
        "educational qualifications",
        "academic qualifications"
    ],

    "projects": [
        "projects",
        "personal projects",
        "academic projects",
        "project experience"
    ],

    "certifications": [
        "certifications",
        "certificates",
        "licenses and certifications"
    ]
}


# Convert heading aliases into a lookup dictionary
HEADING_LOOKUP = {}

for section_name, aliases in SECTION_ALIASES.items():
    for alias in aliases:
        HEADING_LOOKUP[alias] = section_name


def normalize_heading(line: str) -> str:
    """Normalize a possible resume heading."""

    line = re.sub(
        r"^\s*\d+(?:\.\d+)*[\).:-]?\s*",
        "",
        line
    )

    line = line.strip(" \t:|–—-")

    line = re.sub(r"\s+", " ", line)

    return line.casefold()


def identify_heading(line: str):
    """Identify a recognized section heading."""

    normalized = normalize_heading(line)

    if normalized in HEADING_LOOKUP:
        return HEADING_LOOKUP[normalized], ""

    # Handle headings such as Skills: Python, SQL
    if ":" in line:
        heading, remaining_text = line.split(":", 1)

        normalized = normalize_heading(heading)

        if normalized in HEADING_LOOKUP:
            return (
                HEADING_LOOKUP[normalized],
                remaining_text.strip()
            )

    return None, None


def extract_sections(text: str) -> dict:
    """
    Extract common sections from cleaned resume text.

    This is rule-based heading detection.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    section_names = list(SECTION_ALIASES.keys())
    section_names.append("other")

    sections = {
        name: [] for name in section_names
    }

    current_section = "other"

    for line in text.splitlines():

        section_name, remaining_text = identify_heading(line)

        if section_name is not None:
            current_section = section_name

            if remaining_text:
                sections[current_section].append(remaining_text)

        elif line.strip():
            sections[current_section].append(line.strip())

    # Convert lists into strings
    result = {}

    for name, lines in sections.items():
        result[name] = "\n".join(lines).strip()

    return result
