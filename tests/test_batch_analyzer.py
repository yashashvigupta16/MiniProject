"""
Tests for Batch Resume Analyzer (Recruiter Mode)
"""

import pytest
from io import BytesIO
import pymupdf
from docx import Document

from ml_engine.batch_analyzer import (
    BatchResumeAnalyzer,
    CandidateProfile,
    CandidateAnalysis,
    BatchAnalysisResult,
    create_candidate_comparison,
    export_shortlist
)


def create_test_pdf(content: str) -> bytes:
    """Create a sample PDF in memory."""
    pdf = pymupdf.open()
    page = pdf.new_page()
    page.insert_text((50, 50), content)
    pdf_bytes = pdf.tobytes()
    pdf.close()
    return pdf_bytes


def create_test_docx(content: str) -> bytes:
    """Create a sample DOCX in memory."""
    document = Document()
    for line in content.split('\n'):
        if line.strip():
            document.add_paragraph(line)
    buffer = BytesIO()
    document.save(buffer)
    return buffer.getvalue()


def create_sample_resume(name: str, skills: str, experience: str = "") -> bytes:
    """Create a sample resume PDF."""
    content = f"""
{name}
Skills: {skills}
Experience: {experience}
Education: Bachelor's in Computer Science
"""
    return create_test_pdf(content)


# Sample job description
SAMPLE_JD = """
Job Title: Machine Learning Engineer

Required Skills:
Python, Machine Learning, SQL, Pandas

Preferred Skills:
PyTorch, TensorFlow, Docker

Experience: 2+ years of ML experience
Education: Bachelor's in Computer Science or related field

Responsibilities:
Build and deploy machine learning models.
Process and analyze large datasets.
Collaborate with engineering teams.
"""


@pytest.fixture
def batch_analyzer():
    """Create a BatchResumeAnalyzer instance."""
    return BatchResumeAnalyzer()


@pytest.fixture
def sample_resumes():
    """Create sample resume files for testing."""
    return [
        {
            "file_bytes": create_sample_resume(
                "Alice Johnson",
                "Python, Machine Learning, Pandas, NumPy, SQL",
                "2 years as ML Engineer at TechCorp"
            ),
            "filename": "alice_resume.pdf",
            "candidate_id": "cand_001"
        },
        {
            "file_bytes": create_sample_resume(
                "Bob Smith",
                "Python, SQL, Tableau, Excel",
                "3 years as Data Analyst at DataInc"
            ),
            "filename": "bob_resume.pdf",
            "candidate_id": "cand_002"
        },
        {
            "file_bytes": create_sample_resume(
                "Carol Davis",
                "Python, Machine Learning, PyTorch, TensorFlow, Docker, SQL, AWS",
                "4 years as ML Engineer at AIStartup"
            ),
            "filename": "carol_resume.pdf",
            "candidate_id": "cand_003"
        }
    ]


class TestBatchResumeAnalyzer:
    """Tests for BatchResumeAnalyzer class."""
    
    def test_process_single_resume(self, batch_analyzer):
        """Test processing a single resume file."""
        resume_file = {
            "file_bytes": create_sample_resume("Test User", "Python, SQL"),
            "filename": "test.pdf",
            "candidate_id": "test_001"
        }
        
        profile = batch_analyzer.process_resume_file(
            resume_file["file_bytes"],
            resume_file["filename"],
            resume_file["candidate_id"]
        )
        
        assert isinstance(profile, CandidateProfile)
        assert profile.candidate_id == "test_001"
        assert profile.filename == "test.pdf"
        assert profile.status == "success"
        assert "Python" in profile.extracted_skills
        assert "SQL" in profile.extracted_skills
    
    def test_process_resume_error_handling(self, batch_analyzer):
        """Test error handling for invalid resume."""
        profile = batch_analyzer.process_resume_file(
            b"not a valid pdf",
            "invalid.pdf",
            "test_002"
        )
        
        assert profile.status == "error"
        assert profile.error is not None
    
    def test_analyze_candidate(self, batch_analyzer, sample_resumes):
        """Test analyzing a single candidate against job."""
        profile = batch_analyzer.process_resume_file(
            sample_resumes[0]["file_bytes"],
            sample_resumes[0]["filename"],
            sample_resumes[0]["candidate_id"]
        )
        
        analysis = batch_analyzer.analyze_candidate(profile, SAMPLE_JD)
        
        assert isinstance(analysis, CandidateAnalysis)
        assert analysis.candidate_id == "cand_001"
        assert analysis.job_title == "Machine Learning Engineer"
        assert "compatibility_score" in analysis.compatibility_analysis
        assert analysis.compatibility_analysis["compatibility_score"] >= 0
    
    def test_rank_candidates(self, batch_analyzer, sample_resumes):
        """Test ranking multiple candidates."""
        profiles = []
        for rf in sample_resumes:
            profile = batch_analyzer.process_resume_file(
                rf["file_bytes"], rf["filename"], rf["candidate_id"]
            )
            profiles.append(profile)
        
        analyses = []
        for profile in profiles:
            analysis = batch_analyzer.analyze_candidate(profile, SAMPLE_JD)
            analyses.append(analysis)
        
        ranked = batch_analyzer.rank_candidates(analyses)
        
        # Should have 3 candidates
        assert len(ranked) == 3
        
        # Ranks should be 1, 2, 3
        assert ranked[0].rank == 1
        assert ranked[1].rank == 2
        assert ranked[2].rank == 3
        
        # Scores should be in descending order
        scores = [c.compatibility_analysis["compatibility_score"] for c in ranked]
        assert scores == sorted(scores, reverse=True)
        
        # Carol (cand_003) should rank highest - has most matching skills
        assert ranked[0].candidate_id == "cand_003"
    
    def test_rank_candidates_tiebreaker_semantic(self, batch_analyzer):
        """Test semantic tiebreaker."""
        # Create two similar candidates
        resume1 = create_sample_resume("User1", "Python, Machine Learning, SQL")
        resume2 = create_sample_resume("User2", "Python, Machine Learning, SQL")
        
        p1 = batch_analyzer.process_resume_file(resume1, "u1.pdf", "u1")
        p2 = batch_analyzer.process_resume_file(resume2, "u2.pdf", "u2")
        
        a1 = batch_analyzer.analyze_candidate(p1, SAMPLE_JD)
        a2 = batch_analyzer.analyze_candidate(p2, SAMPLE_JD)
        
        ranked = batch_analyzer.rank_candidates([a1, a2], tiebreaker="semantic")
        
        # Both should have ranks
        assert ranked[0].rank == 1
        assert ranked[1].rank == 2
    
    def test_analyze_batch(self, batch_analyzer, sample_resumes):
        """Test full batch analysis."""
        result = batch_analyzer.analyze_batch(sample_resumes, SAMPLE_JD)
        
        assert isinstance(result, BatchAnalysisResult)
        assert result.total_candidates == 3
        assert len(result.candidates) == 3
        assert len(result.ranked_candidates) == 3
        assert result.job_title == "Machine Learning Engineer"
        assert result.processing_time_ms > 0
        
        # Check summary
        summary = result.summary
        assert summary["total_candidates"] == 3
        assert summary["successful_parses"] == 3
        assert summary["failed_parses"] == 0
        assert "avg_compatibility" in summary
        assert "top_candidate" in summary
        assert summary["top_candidate"]["candidate_id"] == "cand_003"
    
    def test_analyze_batch_with_failed_parse(self, batch_analyzer, sample_resumes):
        """Test batch analysis with one failed resume."""
        # Add an invalid resume
        bad_resume = {
            "file_bytes": b"not a pdf",
            "filename": "bad.pdf",
            "candidate_id": "bad_001"
        }
        all_resumes = sample_resumes + [bad_resume]
        
        result = batch_analyzer.analyze_batch(all_resumes, SAMPLE_JD)
        
        assert result.total_candidates == 4
        assert result.summary["successful_parses"] == 3
        assert result.summary["failed_parses"] == 1
        # Failed candidate should have rank but 0 score
        failed = [c for c in result.ranked_candidates if c.candidate_id == "bad_001"]
        assert len(failed) == 1
        assert failed[0].compatibility_analysis["compatibility_score"] == 0.0


class TestCandidateComparison:
    """Tests for candidate comparison utilities."""
    
    def test_create_candidate_comparison(self, batch_analyzer, sample_resumes):
        """Test creating candidate comparison data."""
        result = batch_analyzer.analyze_batch(sample_resumes, SAMPLE_JD)
        
        comparison = create_candidate_comparison(result.ranked_candidates)
        
        assert "candidates" in comparison
        assert "skills_matrix" in comparison
        assert "score_breakdown" in comparison
        
        assert len(comparison["candidates"]) == 3
        assert len(comparison["score_breakdown"]) == 3
        
        # Check candidate data structure
        cand = comparison["candidates"][0]
        assert "rank" in cand
        assert "compatibility_score" in cand
        assert "required_matched" in cand
        assert "required_missing" in cand
        assert "sections" in cand
        
        # Skills matrix should have all skills
        assert len(comparison["skills_matrix"]) > 0
    
    def test_create_candidate_comparison_top_n(self, batch_analyzer, sample_resumes):
        """Test limiting comparison to top N."""
        result = batch_analyzer.analyze_batch(sample_resumes, SAMPLE_JD)
        
        comparison = create_candidate_comparison(result.ranked_candidates, top_n=2)
        
        assert len(comparison["candidates"]) == 2
        assert len(comparison["score_breakdown"]) == 2
    
    def test_export_shortlist_json(self, batch_analyzer, sample_resumes):
        """Test exporting shortlist as JSON."""
        result = batch_analyzer.analyze_batch(sample_resumes, SAMPLE_JD)
        
        json_output = export_shortlist(result.ranked_candidates, top_n=2, format="json")
        
        import json
        parsed = json.loads(json_output)
        assert len(parsed) == 2
        assert parsed[0]["rank"] == 1
        assert "compatibility_score" in parsed[0]
        assert "required_skills_matched" in parsed[0]
    
    def test_export_shortlist_csv(self, batch_analyzer, sample_resumes):
        """Test exporting shortlist as CSV."""
        result = batch_analyzer.analyze_batch(sample_resumes, SAMPLE_JD)
        
        csv_output = export_shortlist(result.ranked_candidates, top_n=2, format="csv")
        
        assert "rank" in csv_output
        assert "candidate_id" in csv_output
        assert "compatibility_score" in csv_output
        lines = csv_output.strip().split('\n')
        assert len(lines) == 3  # header + 2 candidates
    
    def test_export_shortlist_dict(self, batch_analyzer, sample_resumes):
        """Test exporting shortlist as dict."""
        result = batch_analyzer.analyze_batch(sample_resumes, SAMPLE_JD)
        
        dict_output = export_shortlist(result.ranked_candidates, top_n=2, format="dict")
        
        assert isinstance(dict_output, list)
        assert len(dict_output) == 2
        assert dict_output[0]["rank"] == 1


class TestCustomWeights:
    """Tests for custom ranking weights."""
    
    def test_custom_weights(self, sample_resumes):
        """Test batch analyzer with custom weights."""
        # Weight semantic similarity higher
        custom_weights = {
            "required_skills": 0.30,
            "semantic_similarity": 0.50,
            "preferred_skills": 0.20
        }
        
        analyzer = BatchResumeAnalyzer(ranking_weights=custom_weights)
        result = analyzer.analyze_batch(sample_resumes, SAMPLE_JD)
        
        # Should still rank candidates
        assert len(result.ranked_candidates) == 3
        # Custom weights should affect scores
        for c in result.ranked_candidates:
            assert c.compatibility_analysis["weights"] == custom_weights


class TestDocxSupport:
    """Test DOCX file processing in batch."""
    
    def test_process_docx_resume(self, batch_analyzer):
        """Test processing a DOCX resume."""
        docx_content = """
Jane Doe
Skills: Python, Machine Learning, Docker, Kubernetes
Experience: 3 years DevOps Engineer
Education: MS Computer Science
"""
        docx_bytes = create_test_docx(docx_content)
        
        profile = batch_analyzer.process_resume_file(
            docx_bytes,
            "jane.docx",
            "jane_001"
        )
        
        assert profile.status == "success"
        assert profile.file_type == "docx"
        assert "Python" in profile.extracted_skills
        assert "Docker" in profile.extracted_skills
    
    def test_batch_mixed_formats(self, batch_analyzer):
        """Test batch with mixed PDF and DOCX."""
        pdf_resume = create_sample_resume("PDF User", "Python, SQL")
        docx_resume = create_test_docx("DOCX User\nSkills: Python, Docker, AWS")
        
        resumes = [
            {"file_bytes": pdf_resume, "filename": "user1.pdf", "candidate_id": "u1"},
            {"file_bytes": docx_resume, "filename": "user2.docx", "candidate_id": "u2"}
        ]
        
        result = batch_analyzer.analyze_batch(resumes, SAMPLE_JD)
        
        assert result.total_candidates == 2
        assert result.summary["successful_parses"] == 2
        # Both should have ranks
        ranks = [c.rank for c in result.ranked_candidates]
        assert set(ranks) == {1, 2}


if __name__ == "__main__":
    pytest.main([__file__, "-v"])