from datetime import datetime
from typing import Any
from pydantic import BaseModel


class BatchRankingItem(BaseModel):
    id: int
    external_candidate_id: str
    filename: str
    rank: int
    compatibility_score: float
    required_coverage: float
    semantic_similarity: float
    parse_status: str
    parse_error: str | None = None
    matched_required_skills: list[str] = []
    missing_required_skills: list[str] = []
    matched_preferred_skills: list[str] = []
    missing_preferred_skills: list[str] = []
    additional_skills: list[str] = []


class BatchRunResponse(BaseModel):
    id: int
    job_title: str
    total_candidates: int
    tiebreaker: str
    ranking_weights: dict[str, float]
    summary: dict[str, Any]
    processing_time_ms: float
    created_at: datetime
    rankings: list[BatchRankingItem]


class BatchRunSummaryItem(BaseModel):
    id: int
    job_title: str
    total_candidates: int
    tiebreaker: str
    summary: dict[str, Any]
    processing_time_ms: float
    created_at: datetime
