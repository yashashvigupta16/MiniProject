from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.api.dependencies import get_current_user
from backend.database import get_db
from backend.models.roadmap import RoadmapProgress
from backend.models.user import User
from backend.schemas.workspace import RoadmapItemResponse, RoadmapToggleRequest

router = APIRouter(prefix="/roadmap", tags=["Roadmap"])


@router.get("", response_model=list[RoadmapItemResponse])
def list_roadmap(
    analysis_id: int | None = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    stmt = select(RoadmapProgress).where(RoadmapProgress.user_id == current_user.id)
    if analysis_id is not None:
        stmt = stmt.where(RoadmapProgress.analysis_id == analysis_id)
    return db.scalars(stmt).all()


@router.put("/toggle", response_model=RoadmapItemResponse)
def toggle_roadmap_task(
    payload: RoadmapToggleRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    analysis_filter = (
        RoadmapProgress.analysis_id.is_(None)
        if payload.analysis_id is None
        else RoadmapProgress.analysis_id == payload.analysis_id
    )
    item = db.scalar(
        select(RoadmapProgress).where(
            RoadmapProgress.user_id == current_user.id,
            analysis_filter,
            RoadmapProgress.task_key == payload.task_key,
        )
    )
    if item is None:
        item = RoadmapProgress(
            user_id=current_user.id,
            analysis_id=payload.analysis_id,
            task_key=payload.task_key,
            skill_name=payload.skill_name,
            phase=payload.phase,
            is_completed=payload.is_completed,
        )
        db.add(item)
    else:
        item.is_completed = payload.is_completed

    db.commit()
    db.refresh(item)
    return item