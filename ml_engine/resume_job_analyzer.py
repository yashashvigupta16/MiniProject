from ml_engine.skill_gap_analyzer import analyze_skill_gaps
from ml_engine.compatibility_scorer import calculate_compatibility_score
from ml_engine.skill_extractor import extract_skills_from_text
from ml_engine.skill_matcher import match_skills
from ml_engine.semantic_matcher import SemanticMatcher
from core.parser.job_parser import parse_job_description


class ResumeJobAnalyzer:

    def __init__(self):
        self.semantic_matcher = SemanticMatcher()

    def analyze(self, resume_text: str, job_description: str) -> dict:

        if not isinstance(resume_text, str):
            raise TypeError("Resume text must be a string.")

        if not isinstance(job_description, str):
            raise TypeError("Job description must be a string.")

        if not resume_text.strip():
            raise ValueError("Resume text cannot be empty.")

        if not job_description.strip():
            raise ValueError("Job description cannot be empty.")

        # Step 1: Extract skills from resume
        resume_skills = extract_skills_from_text(resume_text)

        # Step 2: Parse job description
        job_data = parse_job_description(job_description)

        required_skills = job_data["required_skills"]
        preferred_skills = job_data["preferred_skills"]

        # Step 3: Match resume skills against job requirements
        skill_results = match_skills(
            resume_skills,
            required_skills,
            preferred_skills
        )
        skill_gap_results = analyze_skill_gaps(
            resume_skills,
            required_skills,
            preferred_skills
        )
        # Step 4: Calculate semantic similarity
        semantic_results = self.semantic_matcher.calculate_similarity(
            resume_text,
            job_description
        )
        compatibility_results = calculate_compatibility_score(
            skill_results,
            semantic_results
)

        # Step 5: Return combined analysis
        return {
            "resume_skills": resume_skills,
            "job_title": job_data["job_title"],
            "skill_analysis": skill_results,
            "skill_gap_analysis": skill_gap_results,
            "semantic_analysis": semantic_results,
            "compatibility_analysis": compatibility_results
        }
