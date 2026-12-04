from sqlalchemy.orm import Session

from core.parser.job_parser import parse_job_description
from core.parser.resume_pipeline import process_resume
from core.preprocessing.text_cleaner import clean_text
from core.section_extraction.section_extractor import extract_sections
from backend.models.analysis import Analysis
from backend.models.job import JobDescription
from backend.models.resume import Resume
from backend.models.user import User
from backend.schemas.analyze import AnalysisResponse
from ml_engine.resume_job_analyzer import ResumeJobAnalyzer


def _build_explanation(job_title: str, result: dict) -> str:
    sa = result["skill_analysis"]
    ca = result["compatibility_analysis"]
    matched = len(sa["required_matched"])
    total_req = len(sa["required_skills"])
    missing = sa["required_missing"][:3]
    text = (
        f"Matched {matched} of {total_req} required skills for {job_title or 'this role'} "
        f"({ca['compatibility_score']}% overall compatibility, "
        f"{round(result['semantic_analysis']['cosine_similarity'] * 100, 1)}% semantic similarity)."
    )
    if missing:
        text += f" Priority gaps: {', '.join(missing)}."
    return text


def to_analysis_response(analysis: Analysis) -> AnalysisResponse:
    return AnalysisResponse(
        id=analysis.id,
        job_title=analysis.job_description.title if analysis.job_description else "",
        resume_filename=analysis.resume.filename if analysis.resume else "",
        compatibility_score=analysis.compatibility_score,
        required_coverage=analysis.required_coverage,
        preferred_coverage=analysis.preferred_coverage,
        cosine_similarity=analysis.cosine_similarity,
        component_scores=analysis.component_scores,
        scoring_weights=analysis.scoring_weights,
        matched_required_skills=analysis.matched_required_skills,
        missing_required_skills=analysis.missing_required_skills,
        matched_preferred_skills=analysis.matched_preferred_skills,
        missing_preferred_skills=analysis.missing_preferred_skills,
        additional_skills=analysis.additional_skills,
        status=analysis.status,
        explanation=analysis.explanation,
        created_at=analysis.created_at,
    )


def _persist_analysis(
    db: Session,
    analyzer: ResumeJobAnalyzer,
    user: User,
    raw_text: str,
    cleaned_text: str,
    filename: str,
    file_type: str,
    sections: dict,
    resume_metadata: dict,
    job_description: str,
    job_title_override: str | None,
) -> Analysis:
    result = analyzer.analyze(cleaned_text, job_description)
    job_data = parse_job_description(job_description)
    final_title = (job_title_override or "").strip() or job_data["job_title"] or "Untitled role"

    resume_row = Resume(
        user_id=user.id,
        filename=filename,
        file_type=file_type,
        raw_text=raw_text,
        cleaned_text=cleaned_text,
        sections=sections,
        metadata_json=resume_metadata,
        extracted_skills=result["resume_skills"],
        parse_status="success",
    )
    db.add(resume_row)

    job_row = JobDescription(
        user_id=user.id,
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
    db.flush()  # populates resume_row.id and job_row.id

    sa = result["skill_analysis"]
    ca = result["compatibility_analysis"]
    sem = result["semantic_analysis"]

    analysis_row = Analysis(
        user_id=user.id,
        resume_id=resume_row.id,
        job_description_id=job_row.id,
        compatibility_score=ca["compatibility_score"],
        required_coverage=sa["required_coverage"],
        preferred_coverage=sa["preferred_coverage"],
        cosine_similarity=sem["cosine_similarity"],
        scoring_weights=ca["weights"],
        component_scores=ca["component_scores"],
        matched_required_skills=sa["required_matched"],
        missing_required_skills=sa["required_missing"],
        matched_preferred_skills=sa["preferred_matched"],
        missing_preferred_skills=sa["preferred_missing"],
        additional_skills=sa["additional_resume_skills"],
        status="Saved",
        explanation=_build_explanation(final_title, result),
    )
    db.add(analysis_row)
    db.commit()
    db.refresh(analysis_row)
    return analysis_row


def run_and_save_text_analysis(
    db: Session,
    analyzer: ResumeJobAnalyzer,
    user: User,
    resume_text: str,
    job_description: str,
    job_title: str | None = None,
    filename: str = "Pasted resume",
) -> Analysis:
    cleaned = clean_text(resume_text)
    sections = extract_sections(cleaned)
    return _persist_analysis(
        db=db,
        analyzer=analyzer,
        user=user,
        raw_text=resume_text,
        cleaned_text=cleaned,
        filename=filename,
        file_type="text",
        sections=sections,
        resume_metadata={"character_count": len(resume_text), "cleaned_character_count": len(cleaned)},
        job_description=job_description,
        job_title_override=job_title,
    )


def run_and_save_file_analysis(
    db: Session,
    analyzer: ResumeJobAnalyzer,
    user: User,
    file_bytes: bytes,
    filename: str,
    job_description: str,
    job_title: str | None = None,
) -> Analysis:
    parsed = process_resume(file_bytes, filename)
    return _persist_analysis(
        db=db,
        analyzer=analyzer,
        user=user,
        raw_text=parsed["raw_text"],
        cleaned_text=parsed["cleaned_text"],
        filename=parsed["filename"],
        file_type=parsed["file_type"],
        sections=parsed["sections"],
        resume_metadata=parsed["metadata"],
        job_description=job_description,
        job_title_override=job_title,
    )