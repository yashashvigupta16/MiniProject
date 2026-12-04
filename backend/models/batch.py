from datetime import datetime
from typing import Any
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base


class BatchRun(Base):
    __tablename__ = "batch_runs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    recruiter_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True
    )
    job_description_id: Mapped[int] = mapped_column(
        ForeignKey("job_descriptions.id", ondelete="CASCADE"), nullable=False, index=True
    )

    # Matches BatchResumeAnalyzer.analyze_batch()
    ranking_weights: Mapped[dict[str, float]] = mapped_column(JSONB, default=dict, nullable=False)
    tiebreaker: Mapped[str] = mapped_column(String(50), default="semantic_similarity", nullable=False)
    total_candidates: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    summary: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict, nullable=False)
    processing_time_ms: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    recruiter = relationship("User", back_populates="batch_runs")
    job_description = relationship("JobDescription", back_populates="batch_runs")
    rankings = relationship("CandidateRanking", back_populates="batch_run", cascade="all, delete-orphan")


class CandidateRanking(Base):
    __tablename__ = "candidate_rankings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    batch_run_id: Mapped[int] = mapped_column(
        ForeignKey("batch_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    resume_id: Mapped[int] = mapped_column(
        ForeignKey("resumes.id", ondelete="CASCADE"), nullable=False, index=True
    )
    analysis_id: Mapped[int | None] = mapped_column(
        ForeignKey("analyses.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # Matches CandidateAnalysis / CandidateProfile
    external_candidate_id: Mapped[str] = mapped_column(String(100), nullable=False)
    rank: Mapped[int] = mapped_column(Integer, nullable=False)
    compatibility_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    required_coverage: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    semantic_similarity: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    parse_status: Mapped[str] = mapped_column(String(30), default="success", nullable=False)
    parse_error: Mapped[str | None] = mapped_column(Text, nullable=True)

    batch_run = relationship("BatchRun", back_populates="rankings")
    resume = relationship("Resume", back_populates="candidate_rankings")
    analysis = relationship("Analysis", back_populates="candidate_rankings")