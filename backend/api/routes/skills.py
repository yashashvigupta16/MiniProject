from fastapi import APIRouter, Query

from ml_engine.skill_vocabulary import (
    CANONICAL_SKILLS,
    SKILL_CATEGORIES,
    get_all_categories,
)

router = APIRouter(prefix="/skills", tags=["Skills Catalog"])


@router.get("/catalog")
def get_skill_catalog():
    return {
        "total_skills": len(CANONICAL_SKILLS),
        "total_categories": len(SKILL_CATEGORIES),
        "categories": get_all_categories(),
        "skills_by_category": SKILL_CATEGORIES,
    }


@router.get("/search")
def search_skills(
    q: str = Query(default="", min_length=0),
    category: str | None = Query(default=None),
    limit: int = Query(default=50, ge=1, le=200),
):
    pool = SKILL_CATEGORIES.get(category, CANONICAL_SKILLS) if category else CANONICAL_SKILLS
    query = q.strip().lower()
    matches = [s for s in pool if not query or query in s.lower()]
    return {
        "query": q,
        "category": category,
        "count": len(matches[:limit]),
        "results": matches[:limit],
    }
