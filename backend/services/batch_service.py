import csv
import io
import json
from sqlalchemy.orm import Session

from backend.models.analysis import Analysis
from backend.models.batch import BatchRun, CandidateRanking
from backend.models.job import JobDescription
from backend.models.resume import Resume
from backend.models.user import User
from backend.schemas.batch import BatchRankingItem, BatchRunResponse, BatchRunSummaryItem
from core.parser.job_parser import parse_job_description
from ml_engine.batch_analyzer import BatchResumeAnalyzer


def to_batch_run_response(batch_run: BatchRun) -> BatchRunResponse:
    ordered = sorted(batch_run.rankings, key=lambda r: r.rank)
    items: list[BatchRankingItem] = []
    for r in ordered:
        sa = r.analysis
        items.append(
            BatchRankingItem(
                id=r.id,
                external_candidate_id=r.external_candidate_id,
                filename=r.resume.filename if r.resume else r.external_candidate_id,
                rank=r.rank,
                compatibility_score=r.compatibility_score,
                required_coverage=r.required_coverage,
                semantic_similarity=r.semantic_similarity,
                parse_status=r.parse_status,
                parse_error=r.parse_error,
                matched_required_skills=sa.matched_required_skills if sa else [],
                missing_required_skills=sa.missing_required_skills if sa else [],
                matched_preferred_skills=sa.matched_preferred_skills if sa else [],
                missing_preferred_skills=sa.missing_preferred_skills if sa else [],
                additional_skills=sa.additional_skills if sa else [],
            )
        )

    return BatchRunResponse(
        id=batch_run.id,
        job_title=batch_run.job_description.title if batch_run.job_description else "",
        total_candidates=batch_run.total_candidates,
        tiebreaker=batch_run.tiebreaker,
        ranking_weights=batch_run.ranking_weights,
        summary=batch_run.summary,
        processing_time_ms=batch_run.processing_time_ms,
        created_at=batch_run.created_at,
        rankings=items,
    )


def to_batch_summary_item(batch_run: BatchRun) -> BatchRunSummaryItem:
    return BatchRunSummaryItem(
        id=batch_run.id,
        job_title=batch_run.job_description.title if batch_run.job_description else "",
        total_candidates=batch_run.total_candidates,
        tiebreaker=batch_run.tiebreaker,
        summary=batch_run.summary,
        processing_time_ms=batch_run.processing_time_ms,
        created_at=batch_run.created_at,
    )


def run_and_save_batch_analysis(
    db: Session,
    batch_analyzer: BatchResumeAnalyzer,
    recruiter: User,
    resume_files: list[dict],
    job_description: str,
    job_title: str | None = None,
    tiebreaker: str = "semantic",
) -> BatchRun:
    result = batch_analyzer.analyze_batch(
        resume_files=resume_files,
        job_description=job_description,
        tiebreaker=tiebreaker,
    )
    job_data = parse_job_description(job_description)
    final_title = (job_title or "").strip() or job_data["job_title"] or result.job_title or "Untitled role"

    job_row = JobDescription(
        user_id=recruiter.id,
        title=final_title,
        raw_text=job_description,
        cleaned_text=job_data["cleaned_text"],
        required_skills=job_data["required_skills"],
        preferred_skills=job_data["preferred_skills"],
        education=job_data["education"],
        experience=job_data["experience"],
        responsibilities=job_data["responsibilities"],
        metadata_json=job_data["metadata"],
    )
    db.add(job_row)
    db.flush()

    weights = batch_analyzer.ranking_weights or {
        "required_skills": 0.50,
        "semantic_similarity": 0.30,
        "preferred_skills": 0.20,
    }
    batch_row = BatchRun(
        recruiter_id=recruiter.id,
        job_description_id=job_row.id,
        ranking_weights=weights,
        tiebreaker=tiebreaker,
        total_candidates=result.total_candidates,
        summary=result.summary,
        processing_time_ms=result.processing_time_ms,
    )
    db.add(batch_row)
    db.flush()

    for cand in result.ranked_candidates:
        prof = cand.profile
        resume_row = Resume(
            user_id=None,
            filename=prof.filename,
            file_type=prof.file_type,
            raw_text=prof.raw_text,
            cleaned_text=prof.cleaned_text,
            sections=prof.sections,
            metadata_json=prof.metadata,
            extracted_skills=prof.extracted_skills,
            parse_status=prof.status,
            parse_error=prof.error,
        )
        db.add(resume_row)
        db.flush()

        analysis_id = None
        sa = cand.skill_analysis or {}
        ca = cand.compatibility_analysis or {}
        sem = cand.semantic_analysis or {}
        if prof.status == "success":
            analysis_row = Analysis(
                user_id=None,
                resume_id=resume_row.id,
                job_description_id=job_row.id,
                compatibility_score=ca.get("compatibility_score", 0.0),
                required_coverage=sa.get("required_coverage", 0.0),
                preferred_coverage=sa.get("preferred_coverage", 0.0),
                cosine_similarity=sem.get("cosine_similarity", 0.0),
                scoring_weights=ca.get("weights", weights),
                component_scores=ca.get("component_scores", {}),
                matched_required_skills=sa.get("required_matched", []),
                missing_required_skills=sa.get("required_missing", []),
                matched_preferred_skills=sa.get("preferred_matched", []),
                missing_preferred_skills=sa.get("preferred_missing", []),
                additional_skills=sa.get("additional_resume_skills", []),
                status="Saved",
            )
            db.add(analysis_row)
            db.flush()
            analysis_id = analysis_row.id

        ranking_row = CandidateRanking(
            batch_run_id=batch_row.id,
            resume_id=resume_row.id,
            analysis_id=analysis_id,
            external_candidate_id=cand.candidate_id,
            rank=cand.rank,
            compatibility_score=ca.get("compatibility_score", 0.0),
            required_coverage=sa.get("required_coverage", 0.0),
            semantic_similarity=sem.get("cosine_similarity", 0.0),
            parse_status=prof.status,
            parse_error=prof.error,
        )
        db.add(ranking_row)

    db.commit()
    db.refresh(batch_row)
    return batch_row


def export_batch_shortlist(batch_run: BatchRun, fmt: str = "json", top_n: int | None = None) -> str:
    resp = to_batch_run_response(batch_run)
    rows = resp.rankings[:top_n] if top_n else resp.rankings
    data = [
        {
            "rank": r.rank,
            "candidate_id": r.external_candidate_id,
            "filename": r.filename,
            "compatibility_score": r.compatibility_score,
            "required_coverage": r.required_coverage,
            "semantic_similarity": r.semantic_similarity,
            "matched_required_skills": ", ".join(r.matched_required_skills),
            "missing_required_skills": ", ".join(r.missing_required_skills),
            "parse_status": r.parse_status,
        }
        for r in rows
    ]
    if fmt == "csv":
        buf = io.StringIO()
        fieldnames = [
            "rank",
            "candidate_id",
            "filename",
            "compatibility_score",
            "required_coverage",
            "semantic_similarity",
            "matched_required_skills",
            "missing_required_skills",
            "parse_status",
        ]
        writer = csv.DictWriter(buf, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
        return buf.getvalue()
    return json.dumps(data, indent=2)
