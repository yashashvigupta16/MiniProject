from typing import Literal
from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, Request, Response, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from backend.api.dependencies import get_current_user
from backend.database import get_db
from backend.models.batch import BatchRun, CandidateRanking
from backend.models.user import User
from backend.schemas.batch import BatchRunResponse, BatchRunSummaryItem
from backend.services.batch_service import (
    export_batch_shortlist,
    run_and_save_batch_analysis,
    to_batch_run_response,
    to_batch_summary_item,
)

router = APIRouter(tags=["Recruiter Mode (Batch)"])


@router.post("/batch-analyze", response_model=BatchRunResponse, status_code=status.HTTP_201_CREATED)
async def batch_analyze(
    request: Request,
    files: list[UploadFile] = File(...),
    job_description: str = Form(...),
    job_title: str | None = Form(default=None),
    tiebreaker: Literal["semantic", "required_skills", "preferred_skills"] = Form(default="semantic"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not files:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Upload at least one resume.")
    if not job_description.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Job description cannot be empty.")

    resume_files = []
    for idx, f in enumerate(files, start=1):
        resume_files.append(
            {
                "file_bytes": await f.read(),
                "filename": f.filename or f"candidate_{idx}.pdf",
                "candidate_id": f"cand_{idx:03d}",
            }
        )

    batch_run = run_and_save_batch_analysis(
        db=db,
        batch_analyzer=request.app.state.batch_analyzer,
        recruiter=current_user,
        resume_files=resume_files,
        job_description=job_description,
        job_title=job_title,
        tiebreaker=tiebreaker,
    )
    loaded = db.scalar(
        select(BatchRun)
        .options(
            joinedload(BatchRun.job_description),
            joinedload(BatchRun.rankings).joinedload(CandidateRanking.resume),
            joinedload(BatchRun.rankings).joinedload(CandidateRanking.analysis),
        )
        .where(BatchRun.id == batch_run.id)
    )
    return to_batch_run_response(loaded)


@router.get("/rankings", response_model=list[BatchRunSummaryItem])
def list_batch_runs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rows = db.scalars(
        select(BatchRun)
        .options(joinedload(BatchRun.job_description))
        .where(BatchRun.recruiter_id == current_user.id)
        .order_by(BatchRun.created_at.desc())
    ).all()
    return [to_batch_summary_item(r) for r in rows]


@router.get("/rankings/{batch_run_id}", response_model=BatchRunResponse)
def get_batch_ranking(
    batch_run_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    row = db.scalar(
        select(BatchRun)
        .options(
            joinedload(BatchRun.job_description),
            joinedload(BatchRun.rankings).joinedload(CandidateRanking.resume),
            joinedload(BatchRun.rankings).joinedload(CandidateRanking.analysis),
        )
        .where(BatchRun.id == batch_run_id, BatchRun.recruiter_id == current_user.id)
    )
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Batch ranking not found.")
    return to_batch_run_response(row)


@router.get("/rankings/{batch_run_id}/export")
def export_batch_ranking(
    batch_run_id: int,
    format: Literal["json", "csv"] = Query(default="csv"),
    top_n: int | None = Query(default=None, ge=1),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    row = db.scalar(
        select(BatchRun)
        .options(
            joinedload(BatchRun.job_description),
            joinedload(BatchRun.rankings).joinedload(CandidateRanking.resume),
            joinedload(BatchRun.rankings).joinedload(CandidateRanking.analysis),
        )
        .where(BatchRun.id == batch_run_id, BatchRun.recruiter_id == current_user.id)
    )
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Batch ranking not found.")

    content = export_batch_shortlist(row, fmt=format, top_n=top_n)
    media_type = "text/csv" if format == "csv" else "application/json"
    filename = f"shortlist_batch_{batch_run_id}.{format}"
    return Response(
        content=content,
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
