from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


AnalysisStatus = Literal["Saved", "Applied", "Interview", "Offer", "Rejected"]


class AnalyzeTextRequest(BaseModel):
    resume_text: str = Field(min_length=1)
    job_description: str = Field(min_length=1)
    job_title: str | None = Field(default=None, max_length=255)
    resume_filename: str = Field(default="Pasted resume", max_length=255)


class AnalysisStatusUpdate(BaseModel):
    status: AnalysisStatus


class AnalysisResponse(BaseModel):
    id: int
    job_title: str
    resume_filename: str
    compatibility_score: float
    required_coverage: float
    preferred_coverage: float
    cosine_similarity: float
    component_scores: dict[str, float]
    scoring_weights: dict[str, float]
    matched_required_skills: list[str]
    missing_required_skills: list[str]
    matched_preferred_skills: list[str]
    missing_preferred_skills: list[str]
    additional_skills: list[str]
    status: str
    explanation: str | None = None
    created_at: datetime