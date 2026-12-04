from datetime import datetime
from typing import Any
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True
    )
    resume_id: Mapped[int] = mapped_column(
        ForeignKey("resumes.id", ondelete="CASCADE"), nullable=False, index=True
    )
    job_description_id: Mapped[int] = mapped_column(
        ForeignKey("job_descriptions.id", ondelete="CASCADE"), nullable=False, index=True
    )

    # Matches ResumeJobAnalyzer.analyze() outputs
    compatibility_score: Mapped[float] = mapped_column(Float, nullable=False)
    required_coverage: Mapped[float] = mapped_column(Float, nullable=False)
    preferred_coverage: Mapped[float] = mapped_column(Float, nullable=False)
    cosine_similarity: Mapped[float] = mapped_column(Float, nullable=False)

    scoring_weights: Mapped[dict[str, float]] = mapped_column(JSONB, default=dict, nullable=False)
    component_scores: Mapped[dict[str, float]] = mapped_column(JSONB, default=dict, nullable=False)

    matched_required_skills: Mapped[list[str]] = mapped_column(JSONB, default=list, nullable=False)
    missing_required_skills: Mapped[list[str]] = mapped_column(JSONB, default=list, nullable=False)
    matched_preferred_skills: Mapped[list[str]] = mapped_column(JSONB, default=list, nullable=False)
    missing_preferred_skills: Mapped[list[str]] = mapped_column(JSONB, default=list, nullable=False)
    additional_skills: Mapped[list[str]] = mapped_column(JSONB, default=list, nullable=False)

    # Matches UI My Analyses status & explanation
    status: Mapped[str] = mapped_column(String(30), default="Saved", nullable=False)
    explanation: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    user = relationship("User", back_populates="analyses")
    resume = relationship("Resume", back_populates="analyses")
    job_description = relationship("JobDescription", back_populates="analyses")
    roadmap_items = relationship("RoadmapProgress", back_populates="analysis", cascade="all, delete-orphan")
    candidate_rankings = relationship("CandidateRanking", back_populates="analysis")