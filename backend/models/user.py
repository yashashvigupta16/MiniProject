from datetime import date, datetime
from sqlalchemy import Date, DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(150), nullable=False)
    role: Mapped[str] = mapped_column(String(30), default="candidate", nullable=False)

    # Profile fields matching UI (#p-profile)
    phone: Mapped[str | None] = mapped_column(String(40), nullable=True)
    dob: Mapped[date | None] = mapped_column(Date, nullable=True)
    qualification: Mapped[str | None] = mapped_column(String(200), nullable=True)
    experience_summary: Mapped[str | None] = mapped_column(String(200), nullable=True)
    career_objective: Mapped[str | None] = mapped_column(Text, nullable=True)
    photo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    resumes = relationship("Resume", back_populates="user")
    job_descriptions = relationship("JobDescription", back_populates="user")
    analyses = relationship("Analysis", back_populates="user")
    saved_roles = relationship("SavedRole", back_populates="user", cascade="all, delete-orphan")
    roadmap_items = relationship("RoadmapProgress", back_populates="user", cascade="all, delete-orphan")
    batch_runs = relationship("BatchRun", back_populates="recruiter")