
import re

from ml_engine.skill_normalizer import (
    normalize_skill,
    SKILL_ALIASES
)
from ml_engine.skill_vocabulary import CANONICAL_SKILLS


def extract_skills_from_text(text: str) -> list:

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not text.strip():
        return []

    # Combine canonical names and known aliases.
    skill_terms = set(CANONICAL_SKILLS)
    skill_terms.update(SKILL_ALIASES.keys())

    # Search longer skill names first.
    sorted_terms = sorted(
        skill_terms,
        key=len,
        reverse=True
    )

    extracted = []

    for term in sorted_terms:

        pattern = (
            r"(?<!\w)"
            + re.escape(term)
            + r"(?!\w)"
        )

        if re.search(pattern, text, flags=re.IGNORECASE):

            standard_skill = normalize_skill(term)

            if standard_skill and standard_skill not in extracted:
                extracted.append(standard_skill)

    return extracted
