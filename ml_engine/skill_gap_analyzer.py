
from ml_engine.skill_normalizer import normalize_skills


def analyze_skill_gaps(
    resume_skills: list,
    required_skills: list,
    preferred_skills: list = None
) -> dict:

    if not isinstance(resume_skills, list):
        raise TypeError("Resume skills must be a list.")

    if not isinstance(required_skills, list):
        raise TypeError("Required skills must be a list.")

    if preferred_skills is None:
        preferred_skills = []

    if not isinstance(preferred_skills, list):
        raise TypeError("Preferred skills must be a list.")

    # Normalize all skill lists
    resume_skills = normalize_skills(resume_skills)
    required_skills = normalize_skills(required_skills)
    preferred_skills = normalize_skills(preferred_skills)

    # Convert resume skills into a set for comparison
    resume_skill_set = {
        skill.casefold() for skill in resume_skills
    }

    # Identify missing required and preferred skills
    missing_required = [
        skill for skill in required_skills
        if skill.casefold() not in resume_skill_set
    ]

    missing_preferred = [
        skill for skill in preferred_skills
        if skill.casefold() not in resume_skill_set
    ]

    # Combine missing skills without duplicates
    all_missing = list(dict.fromkeys(
        missing_required + missing_preferred
    ))

    return {
        "missing_required_skills": missing_required,
        "missing_preferred_skills": missing_preferred,
        "all_missing_skills": all_missing,
        "total_missing_skills": len(all_missing)
    }
