
import re
import sys
from pathlib import Path

# Add project root to path for ml_engine imports
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.preprocessing.text_cleaner import clean_text
from ml_engine.skill_vocabulary import UNSTRUCTURED_SKILL_VOCABULARY


# All recognized headings in a job description.
SECTION_HEADINGS = {
    "job title",
    "position",
    "role",
    "required skills",
    "mandatory skills",
    "must have skills",
    "preferred skills",
    "good to have skills",
    "nice to have",
    "education",
    "experience",
    "responsibilities",
    "job responsibilities",
    "key responsibilities",
}

# Headings that belong to each section.
REQUIRED_HEADINGS = {
    "required skills",
    "mandatory skills",
    "must have skills",
}

PREFERRED_HEADINGS = {
    "preferred skills",
    "good to have skills",
    "nice to have",
}

RESPONSIBILITY_HEADINGS = {
    "responsibilities",
    "job responsibilities",
    "key responsibilities",
}

UNSTRUCTURED_SKILL_VOCABULARY = [
    "Python",
    "Java",
    "SQL",
    "R",
    "Excel",
    "Power BI",
    "Tableau",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Statistics",
    "Data Visualization",
    "Data Analysis",
    "Data Mining",
    "Data Modeling",
    "ETL",
    "Microsoft Azure",
    "AWS",
    "Hadoop",
    "Spark",
]



def identify_heading(line):
    """
    Identify a recognized heading.

    Supports:
    Required Skills:
    Required Skills: Python, SQL
    """

    stripped = line.strip()

    if not stripped:
        return None, ""

    # Check standalone headings.
    normalized = stripped.rstrip(":").strip().casefold()

    if normalized in SECTION_HEADINGS:
        return normalized, ""

    # Check headings with inline content.
    if ":" in stripped:
        heading, content = stripped.split(":", 1)
        normalized_heading = heading.strip().casefold()

        if normalized_heading in SECTION_HEADINGS:
            return normalized_heading, content.strip()

    return None, ""


def extract_section(text, headings):
    """
    Extract a section until another recognized heading appears.
    """

    lines = text.splitlines()
    collecting = False
    extracted = []

    for line in lines:
        stripped = line.strip()

        if not stripped:
            continue

        heading, inline_content = identify_heading(stripped)

        if heading is not None:

            # Stop collecting when another section starts.
            if heading not in headings:
                collecting = False
                continue

            # Start collecting the requested section.
            collecting = True

            # Handle inline content.
            if inline_content:
                extracted.append(inline_content)

            continue

        if collecting:
            extracted.append(stripped)

    return "\n".join(extracted).strip()



def extract_job_title(text):
    patterns = [
        r"(?im)^job\s*title\s*:\s*(.+)$",
        r"(?im)^position\s*:\s*(.+)$",
        r"(?im)^role\s*:\s*(.+)$",
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return match.group(1).strip()

    # Fallback for common job titles in unstructured descriptions.
    common_titles = [
        "Data Analyst",
        "Analytics Manager",
        "Data Scientist",
        "Machine Learning Engineer",
        "AI Engineer",
        "Software Engineer",
        "Business Analyst",
        "Data Engineer",
    ]

    for title in common_titles:
        if re.search(r"\b" + re.escape(title) + r"\b", text, re.IGNORECASE):
            return title

    return ""



def extract_skills(section_text):
    if not section_text:
        return []

    skills = []

    for line in section_text.splitlines():

        parts = re.split(r"[,;|]", line)

        for part in parts:
            skill = part.strip(" •-\t")

            if skill:
                skills.append(skill)

    # Remove duplicates while preserving original order.
    unique_skills = []
    seen = set()

    for skill in skills:
        normalized = skill.casefold()

        if normalized not in seen:
            unique_skills.append(skill)
            seen.add(normalized)

    return unique_skills


def extract_skills_from_unstructured_text(text):
    if not text:
        return []

    detected_skills = []

    for skill in UNSTRUCTURED_SKILL_VOCABULARY:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            detected_skills.append(skill)

    return detected_skills


def extract_labeled_value(text, label):
    pattern = rf"(?im)^{re.escape(label)}\s*:\s*(.+)$"

    match = re.search(pattern, text)

    if match:
        return match.group(1).strip()

    return ""


def extract_skill_categories_from_unstructured_text(text):
    if not text:
        return [], []

    required_skills = []
    preferred_skills = []

    preferred_markers = [
        "preferred",
        "preferable",
        "nice to have",
        "desirable",
        "bonus",
        "optional"
    ]

    sentences = re.split(r"(?<=[.!?])\s+", text)

    for sentence in sentences:
        detected = extract_skills_from_unstructured_text(sentence)

        is_preferred = any(
            marker in sentence.casefold()
            for marker in preferred_markers
        )

        target = preferred_skills if is_preferred else required_skills

        for skill in detected:
            if skill.casefold() not in [
                item.casefold() for item in target
            ]:
                target.append(skill)

    return required_skills, preferred_skills


def parse_job_description(text: str) -> dict:

    if not isinstance(text, str):
        raise TypeError("Job description must be a string.")

    cleaned_text = clean_text(text)

    if not cleaned_text:
        raise ValueError("Job description cannot be empty.")

    job_title = extract_job_title(cleaned_text)

    required_text = extract_section(
        cleaned_text,
        REQUIRED_HEADINGS
    )

    preferred_text = extract_section(
        cleaned_text,
        PREFERRED_HEADINGS
    )

    responsibilities = extract_section(
        cleaned_text,
        RESPONSIBILITY_HEADINGS
    )

    required_skills = extract_skills(required_text)
    preferred_skills = extract_skills(preferred_text)

    # Fallback for job descriptions without explicit skill headings.
    if not required_skills and not preferred_skills:
        required_skills, preferred_skills = (
            extract_skill_categories_from_unstructured_text(cleaned_text)
        )

    education = extract_labeled_value(
        cleaned_text,
        "Education"
    )

    experience = extract_labeled_value(
        cleaned_text,
        "Experience"
    )

    return {
        "job_title": job_title,
        "required_skills": required_skills,
        "preferred_skills": preferred_skills,
        "education": education,
        "experience": experience,
        "responsibilities": responsibilities,
        "cleaned_text": cleaned_text,
        "metadata": {
            "character_count": len(cleaned_text)
        }
    }
