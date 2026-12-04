
from ml_engine.skill_normalizer import normalize_skills


def match_skills(
    resume_skills: list,
    required_skills: list,
    preferred_skills: list = None
) -> dict:

    if preferred_skills is None:
        preferred_skills = []

    # Normalize all three skill lists.
    resume = normalize_skills(resume_skills)
    required = normalize_skills(required_skills)
    preferred = normalize_skills(preferred_skills)

    # Create case-insensitive lookup dictionaries.
    resume_lookup = {
        skill.casefold(): skill
        for skill in resume
    }

    # Compare required skills.
    required_matched = [
        skill for skill in required
        if skill.casefold() in resume_lookup
    ]

    required_missing = [
        skill for skill in required
        if skill.casefold() not in resume_lookup
    ]

    # Compare preferred skills.
    preferred_matched = [
        skill for skill in preferred
        if skill.casefold() in resume_lookup
    ]

    preferred_missing = [
        skill for skill in preferred
        if skill.casefold() not in resume_lookup
    ]

    # Find additional skills in the resume.
    job_skill_keys = {
        skill.casefold()
        for skill in required + preferred
    }

    additional_resume_skills = [
        skill for skill in resume
        if skill.casefold() not in job_skill_keys
    ]

    # Calculate coverage percentages.
    required_coverage = (
        len(required_matched) / len(required) * 100
        if required else 0.0
    )

    preferred_coverage = (
        len(preferred_matched) / len(preferred) * 100
        if preferred else 0.0
    )

    return {
        "required_skills": required,
        "required_matched": required_matched,
        "required_missing": required_missing,
        "required_coverage": round(required_coverage, 2),

        "preferred_skills": preferred,
        "preferred_matched": preferred_matched,
        "preferred_missing": preferred_missing,
        "preferred_coverage": round(preferred_coverage, 2),

        "additional_resume_skills": additional_resume_skills
    }

