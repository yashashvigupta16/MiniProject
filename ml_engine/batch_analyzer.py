"""
Batch Resume Analyzer for Recruiter Mode
=========================================

Processes multiple resumes against a single job description,
ranks candidates, and provides comparison utilities.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from pathlib import Path

from ml_engine.resume_job_analyzer import ResumeJobAnalyzer
from ml_engine.skill_extractor import extract_skills_from_text
from core.parser.resume_pipeline import process_resume
from core.parser.job_parser import parse_job_description


@dataclass
class CandidateProfile:
    """Structured candidate information extracted from resume."""
    candidate_id: str
    filename: str
    file_type: str
    raw_text: str
    cleaned_text: str
    sections: Dict[str, str]
    metadata: Dict[str, Any]
    extracted_skills: List[str] = field(default_factory=list)
    status: str = "success"
    error: Optional[str] = None


@dataclass
class CandidateAnalysis:
    """Complete analysis result for one candidate."""
    candidate_id: str
    filename: str
    profile: CandidateProfile
    job_title: str
    skill_analysis: Dict[str, Any]
    skill_gap_analysis: Dict[str, Any]
    semantic_analysis: Dict[str, float]
    compatibility_analysis: Dict[str, Any]
    rank: int = 0


@dataclass
class BatchAnalysisResult:
    """Complete batch analysis result with rankings."""
    job_title: str
    job_description: str
    total_candidates: int
    candidates: List[CandidateAnalysis]
    ranked_candidates: List[CandidateAnalysis]
    summary: Dict[str, Any]
    processing_time_ms: float = 0.0


class BatchResumeAnalyzer:
    """
    Analyzes multiple resumes against a single job description.
    
    Features:
    - Parallel-friendly design (stateless per candidate)
    - Configurable ranking weights
    - Detailed comparison data
    - Error resilience (failed parses don't stop batch)
    """
    
    def __init__(
        self,
        analyzer: Optional[ResumeJobAnalyzer] = None,
        ranking_weights: Optional[Dict[str, float]] = None
    ):
        """
        Initialize batch analyzer.
        
        Args:
            analyzer: ResumeJobAnalyzer instance (creates new if None)
            ranking_weights: Custom weights for compatibility scoring
        """
        self.analyzer = analyzer or ResumeJobAnalyzer()
        self.ranking_weights = ranking_weights
    
    def process_resume_file(
        self,
        file_bytes: bytes,
        filename: str,
        candidate_id: str
    ) -> CandidateProfile:
        """
        Process a single resume file into a CandidateProfile.
        
        Args:
            file_bytes: Raw file bytes
            filename: Original filename
            candidate_id: Unique identifier for this candidate
            
        Returns:
            CandidateProfile with extracted information
        """
        try:
            # Parse and extract sections
            resume_data = process_resume(file_bytes, filename)
            
            # Extract skills from cleaned text (direct call, no job description needed)
            extracted_skills = extract_skills_from_text(resume_data["cleaned_text"])
            
            return CandidateProfile(
                candidate_id=candidate_id,
                filename=filename,
                file_type=resume_data["file_type"],
                raw_text=resume_data["raw_text"],
                cleaned_text=resume_data["cleaned_text"],
                sections=resume_data["sections"],
                metadata=resume_data["metadata"],
                extracted_skills=extracted_skills,
                status="success"
            )
        except Exception as e:
            return CandidateProfile(
                candidate_id=candidate_id,
                filename=filename,
                file_type=Path(filename).suffix[1:].lower() if Path(filename).suffix else "unknown",
                raw_text="",
                cleaned_text="",
                sections={},
                metadata={},
                extracted_skills=[],
                status="error",
                error=str(e)
            )
    
    def analyze_candidate(
        self,
        profile: CandidateProfile,
        job_description: str
    ) -> CandidateAnalysis:
        """
        Analyze a single candidate against the job description.
        
        Args:
            profile: CandidateProfile from process_resume_file
            job_description: Job description text
            
        Returns:
            CandidateAnalysis with all scoring components
        """
        if profile.status == "error":
            # Return minimal analysis for failed parses
            return CandidateAnalysis(
                candidate_id=profile.candidate_id,
                filename=profile.filename,
                profile=profile,
                job_title="",
                skill_analysis={},
                skill_gap_analysis={},
                semantic_analysis={"cosine_similarity": 0.0},
                compatibility_analysis={"compatibility_score": 0.0},
                rank=0
            )
        
        # Use custom weights if provided
        if self.ranking_weights:
            # Temporarily override analyzer's compatibility scorer weights
            # by calling analyze with custom weights in compatibility_scorer
            results = self.analyzer.analyze(
                profile.cleaned_text,
                job_description
            )
            # Recalculate compatibility with custom weights
            from ml_engine.compatibility_scorer import calculate_compatibility_score
            custom_compat = calculate_compatibility_score(
                results["skill_analysis"],
                results["semantic_analysis"],
                self.ranking_weights
            )
            results["compatibility_analysis"] = custom_compat
        else:
            results = self.analyzer.analyze(
                profile.cleaned_text,
                job_description
            )
        
        # Parse job title
        job_data = parse_job_description(job_description)
        
        return CandidateAnalysis(
            candidate_id=profile.candidate_id,
            filename=profile.filename,
            profile=profile,
            job_title=job_data.get("job_title", "Unknown Position"),
            skill_analysis=results["skill_analysis"],
            skill_gap_analysis=results["skill_gap_analysis"],
            semantic_analysis=results["semantic_analysis"],
            compatibility_analysis=results["compatibility_analysis"],
            rank=0  # Will be set after ranking
        )
    
    def rank_candidates(
        self,
        candidates: List[CandidateAnalysis],
        tiebreaker: str = "semantic"
    ) -> List[CandidateAnalysis]:
        """
        Rank candidates by compatibility score with tiebreakers.
        
        Args:
            candidates: List of CandidateAnalysis objects
            tiebreaker: Tiebreaker method - "semantic", "required_skills", "preferred_skills"
            
        Returns:
            Ranked list (highest score first) with rank field populated
        """
        # Sort by compatibility score descending
        sorted_candidates = sorted(
            candidates,
            key=lambda c: (
                c.compatibility_analysis.get("compatibility_score", 0),
                c.semantic_analysis.get("cosine_similarity", 0) if tiebreaker == "semantic" else 0,
                c.skill_analysis.get("required_coverage", 0) if tiebreaker == "required_skills" else 0,
                c.skill_analysis.get("preferred_coverage", 0) if tiebreaker == "preferred_skills" else 0
            ),
            reverse=True
        )
        
        # Assign ranks (1-based)
        for i, candidate in enumerate(sorted_candidates):
            candidate.rank = i + 1
        
        return sorted_candidates
    
    def generate_summary(
        self,
        ranked_candidates: List[CandidateAnalysis]
    ) -> Dict[str, Any]:
        """Generate batch analysis summary statistics."""
        if not ranked_candidates:
            return {
                "total_candidates": 0,
                "successful_parses": 0,
                "failed_parses": 0,
                "avg_compatibility": 0.0,
                "max_compatibility": 0.0,
                "min_compatibility": 0.0,
                "top_candidate": None,
                "skill_coverage_stats": {}
            }
        
        successful = [c for c in ranked_candidates if c.profile.status == "success"]
        failed = [c for c in ranked_candidates if c.profile.status == "error"]
        
        scores = [c.compatibility_analysis.get("compatibility_score", 0) for c in successful]
        required_cov = [c.skill_analysis.get("required_coverage", 0) for c in successful]
        preferred_cov = [c.skill_analysis.get("preferred_coverage", 0) for c in successful]
        semantic_sims = [c.semantic_analysis.get("cosine_similarity", 0) for c in successful]
        
        return {
            "total_candidates": len(ranked_candidates),
            "successful_parses": len(successful),
            "failed_parses": len(failed),
            "avg_compatibility": round(sum(scores) / len(scores), 2) if scores else 0.0,
            "max_compatibility": round(max(scores), 2) if scores else 0.0,
            "min_compatibility": round(min(scores), 2) if scores else 0.0,
            "top_candidate": {
                "candidate_id": ranked_candidates[0].candidate_id,
                "filename": ranked_candidates[0].filename,
                "compatibility_score": ranked_candidates[0].compatibility_analysis.get("compatibility_score", 0)
            } if ranked_candidates else None,
            "skill_coverage_stats": {
                "avg_required_coverage": round(sum(required_cov) / len(required_cov), 2) if required_cov else 0.0,
                "avg_preferred_coverage": round(sum(preferred_cov) / len(preferred_cov), 2) if preferred_cov else 0.0,
                "avg_semantic_similarity": round(sum(semantic_sims) / len(semantic_sims), 4) if semantic_sims else 0.0
            }
        }
    
    def analyze_batch(
        self,
        resume_files: List[Dict[str, Any]],
        job_description: str,
        tiebreaker: str = "semantic"
    ) -> BatchAnalysisResult:
        """
        Analyze multiple resumes against a single job description.
        
        Args:
            resume_files: List of dicts with keys: "file_bytes", "filename", "candidate_id"
            job_description: Job description text
            tiebreaker: Ranking tiebreaker method
            
        Returns:
            BatchAnalysisResult with ranked candidates and summary
        """
        import time
        start_time = time.time()
        
        # Step 1: Process all resume files
        profiles = []
        for i, resume_file in enumerate(resume_files):
            candidate_id = resume_file.get("candidate_id") or f"candidate_{i+1}"
            profile = self.process_resume_file(
                resume_file["file_bytes"],
                resume_file["filename"],
                candidate_id
            )
            profiles.append(profile)
        
        # Step 2: Analyze each candidate
        analyses = []
        for profile in profiles:
            analysis = self.analyze_candidate(profile, job_description)
            analyses.append(analysis)
        
        # Step 3: Rank candidates
        ranked = self.rank_candidates(analyses, tiebreaker)
        
        # Step 4: Generate summary
        summary = self.generate_summary(ranked)
        
        processing_time = (time.time() - start_time) * 1000  # ms
        
        # Parse job title for result
        job_data = parse_job_description(job_description)
        
        return BatchAnalysisResult(
            job_title=job_data.get("job_title", "Unknown Position"),
            job_description=job_description,
            total_candidates=len(resume_files),
            candidates=analyses,
            ranked_candidates=ranked,
            summary=summary,
            processing_time_ms=processing_time
        )


def create_candidate_comparison(
    ranked_candidates: List[CandidateAnalysis],
    top_n: Optional[int] = None
) -> Dict[str, Any]:
    """
    Create a structured comparison of candidates for UI display.
    
    Args:
        ranked_candidates: Ranked list of CandidateAnalysis
        top_n: Limit to top N candidates (None for all)
        
    Returns:
        Dictionary with comparison data suitable for tables/charts
    """
    candidates = ranked_candidates[:top_n] if top_n else ranked_candidates
    
    comparison = {
        "candidates": [],
        "skills_matrix": {},
        "score_breakdown": []
    }
    
    # Collect all unique skills across candidates
    all_skills = set()
    for c in candidates:
        all_skills.update(c.profile.extracted_skills)
        all_skills.update(c.skill_analysis.get("required_matched", []))
        all_skills.update(c.skill_analysis.get("preferred_matched", []))
    
    # Build comparison rows
    for c in candidates:
        candidate_data = {
            "rank": c.rank,
            "candidate_id": c.candidate_id,
            "filename": c.filename,
            "compatibility_score": c.compatibility_analysis.get("compatibility_score", 0),
            "required_coverage": c.skill_analysis.get("required_coverage", 0),
            "preferred_coverage": c.skill_analysis.get("preferred_coverage", 0),
            "semantic_similarity": c.semantic_analysis.get("cosine_similarity", 0),
            "required_matched": c.skill_analysis.get("required_matched", []),
            "required_missing": c.skill_analysis.get("required_missing", []),
            "preferred_matched": c.skill_analysis.get("preferred_matched", []),
            "preferred_missing": c.skill_analysis.get("preferred_missing", []),
            "additional_skills": c.skill_analysis.get("additional_resume_skills", []),
            "extracted_skills": c.profile.extracted_skills,
            "missing_required": c.skill_gap_analysis.get("missing_required_skills", []),
            "missing_preferred": c.skill_gap_analysis.get("missing_preferred_skills", []),
            "sections": {
                "summary": c.profile.sections.get("summary", "")[:200] if c.profile.sections.get("summary") else "",
                "experience": c.profile.sections.get("experience", "")[:300] if c.profile.sections.get("experience") else "",
                "education": c.profile.sections.get("education", "")[:200] if c.profile.sections.get("education") else "",
                "projects": c.profile.sections.get("projects", "")[:200] if c.profile.sections.get("projects") else "",
            }
        }
        comparison["candidates"].append(candidate_data)
        
        # Score breakdown for charts
        comparison["score_breakdown"].append({
            "candidate_id": c.candidate_id,
            "filename": c.filename,
            "required_skills": c.compatibility_analysis.get("component_scores", {}).get("required_skills", 0),
            "semantic_similarity": c.compatibility_analysis.get("component_scores", {}).get("semantic_similarity", 0),
            "preferred_skills": c.compatibility_analysis.get("component_scores", {}).get("preferred_skills", 0),
            "total": c.compatibility_analysis.get("compatibility_score", 0)
        })
    
    # Skills presence matrix
    for skill in sorted(all_skills):
        comparison["skills_matrix"][skill] = {
            c.candidate_id: skill in c.profile.extracted_skills
            for c in candidates
        }
    
    return comparison


def export_shortlist(
    ranked_candidates: List[CandidateAnalysis],
    top_n: int = 5,
    format: str = "json"
) -> Any:
    """
    Export top candidates as shortlist.
    
    Args:
        ranked_candidates: Ranked list of CandidateAnalysis
        top_n: Number of top candidates to include
        format: Export format - "json", "csv", "dict"
        
    Returns:
        Formatted shortlist data
    """
    top_candidates = ranked_candidates[:top_n]
    
    shortlist = []
    for c in top_candidates:
        shortlist.append({
            "rank": c.rank,
            "candidate_id": c.candidate_id,
            "filename": c.filename,
            "compatibility_score": c.compatibility_analysis.get("compatibility_score", 0),
            "required_skills_matched": c.skill_analysis.get("required_matched", []),
            "required_skills_missing": c.skill_analysis.get("required_missing", []),
            "preferred_skills_matched": c.skill_analysis.get("preferred_matched", []),
            "preferred_skills_missing": c.skill_analysis.get("preferred_missing", []),
            "semantic_similarity": c.semantic_analysis.get("cosine_similarity", 0),
            "key_gaps": c.skill_gap_analysis.get("missing_required_skills", [])[:3]
        })
    
    if format == "json":
        import json
        return json.dumps(shortlist, indent=2)
    elif format == "csv":
        import csv
        import io
        if not shortlist:
            return ""
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=shortlist[0].keys())
        writer.writeheader()
        writer.writerows(shortlist)
        return output.getvalue()
    else:  # dict
        return shortlist