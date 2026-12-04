
def calculate_compatibility_score(
    skill_analysis: dict,
    semantic_analysis: dict,
    weights: dict = None
) -> dict:

    # Default scoring weights
    if weights is None:
        weights = {
            "required_skills": 0.50,
            "semantic_similarity": 0.30,
            "preferred_skills": 0.20
        }

    # Validate weights
    if set(weights) != {
        "required_skills",
        "semantic_similarity",
        "preferred_skills"
    }:
        raise ValueError("Invalid weight configuration.")

    if any(
        not isinstance(value, (int, float))
        or isinstance(value, bool)
        or not 0 <= value <= 1
        for value in weights.values()
    ):
        raise ValueError("Weights must be between 0 and 1.")

    if abs(sum(weights.values()) - 1.0) > 1e-9:
        raise ValueError("Weights must add up to 1.0.")

    # Extract component scores
    required_coverage = skill_analysis["required_coverage"]
    preferred_coverage = skill_analysis["preferred_coverage"]
    semantic_similarity = semantic_analysis["cosine_similarity"]

    # Validate score ranges
    if not 0 <= required_coverage <= 100:
        raise ValueError("Required coverage must be between 0 and 100.")

    if not 0 <= preferred_coverage <= 100:
        raise ValueError("Preferred coverage must be between 0 and 100.")

    if not -1 <= semantic_similarity <= 1:
        raise ValueError("Cosine similarity must be between -1 and 1.")

    # Normalize component scores to a 0-100 scale
    semantic_score = max(0.0, semantic_similarity) * 100

    # Calculate weighted compatibility
    compatibility_score = (
        required_coverage * weights["required_skills"]
        + semantic_score * weights["semantic_similarity"]
        + preferred_coverage * weights["preferred_skills"]
    )

    return {
        "compatibility_score": round(compatibility_score, 2),
        "component_scores": {
            "required_skills": required_coverage,
            "semantic_similarity": round(semantic_score, 2),
            "preferred_skills": preferred_coverage
        },
        "weights": weights.copy()
    }
