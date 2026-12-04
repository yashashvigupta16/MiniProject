from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from backend.api.dependencies import get_current_user
from backend.database import get_db
from backend.models.analysis import Analysis
from backend.models.user import User
from backend.schemas.analyze import (
    AnalysisResponse,
    AnalysisStatusUpdate,
    AnalyzeTextRequest,
)
from backend.services.analyzer_service import (
    run_and_save_file_analysis,
    run_and_save_text_analysis,
    to_analysis_response,
)
from core.parser.exceptions import ResumeParsingError

router = APIRouter(tags=["Resume & Job Analysis"])


@router.post("/analyze", response_model=AnalysisResponse, status_code=status.HTTP_201_CREATED)
def analyze_text(
    payload: AnalyzeTextRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        analysis = run_and_save_text_analysis(
            db=db,
            analyzer=request.app.state.resume_analyzer,
            user=current_user,
            resume_text=payload.resume_text,
            job_description=payload.job_description,
            job_title=payload.job_title,
            filename=payload.resume_filename,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    return to_analysis_response(analysis)


@router.post("/analyze/file", response_model=AnalysisResponse, status_code=status.HTTP_201_CREATED)
async def analyze_file(
    request: Request,
    file: UploadFile = File(...),
    job_description: str = Form(...),
    job_title: str | None = Form(default=None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    file_bytes = await file.read()
    try:
        analysis = run_and_save_file_analysis(
            db=db,
            analyzer=request.app.state.resume_analyzer,
            user=current_user,
            file_bytes=file_bytes,
            filename=file.filename or "resume.pdf",
            job_description=job_description,
            job_title=job_title,
        )
    except (ResumeParsingError, ValueError) as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    return to_analysis_response(analysis)


@router.get("/analyses", response_model=list[AnalysisResponse])
def list_analyses(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rows = db.scalars(
        select(Analysis)
        .options(joinedload(Analysis.resume), joinedload(Analysis.job_description))
        .where(Analysis.user_id == current_user.id)
        .order_by(Analysis.created_at.desc())
    ).all()
    return [to_analysis_response(row) for row in rows]


@router.patch("/analyses/{analysis_id}/status", response_model=AnalysisResponse)
def update_analysis_status(
    analysis_id: int,
    payload: AnalysisStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    row = db.scalar(
        select(Analysis)
        .options(joinedload(Analysis.resume), joinedload(Analysis.job_description))
        .where(Analysis.id == analysis_id, Analysis.user_id == current_user.id)
    )
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found.")

    row.status = payload.status
    db.commit()
    db.refresh(row)
    return to_analysis_response(row)


@router.delete("/analyses/{analysis_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_analysis(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    row = db.scalar(
        select(Analysis).where(Analysis.id == analysis_id, Analysis.user_id == current_user.id)
    )
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found.")

    db.delete(row)
    db.commit()