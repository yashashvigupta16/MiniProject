
from ml_engine.resume_job_analyzer import ResumeJobAnalyzer


# Initialize analyzer
print("Initializing Resume Intelligence Engine...")
analyzer = ResumeJobAnalyzer()


# Sample resume
resume = """
PROFESSIONAL SUMMARY

Computer Science student interested in Artificial Intelligence
and Machine Learning. Experienced in Python programming,
data analysis and predictive modelling.

TECHNICAL SKILLS

Python, Java, Machine Learning, Pandas, NumPy,
Scikit-learn, SQL, Matplotlib, Git

PROJECTS

Student Placement Prediction

Developed a machine learning model using Python
and Scikit-learn to predict student placement outcomes.

Performed data preprocessing and exploratory data
analysis using Pandas and NumPy.

EDUCATION

B.Tech Computer Science
"""


# Sample job description
job_description = """
Job Title: AI/ML Intern

Required Skills:
Python, Machine Learning, Pandas, NumPy, Scikit-learn

Preferred Skills:
SQL, Docker, TensorFlow

Experience:
Entry Level

Responsibilities:
Develop machine learning models.
Perform data analysis and preprocessing.
Work with Python-based ML libraries.
"""


# Run analysis
print("\nRunning resume analysis...")

result = analyzer.analyze(
    resume,
    job_description
)


# Display results
print("\n" + "=" * 60)
print("RESUME INTELLIGENCE ANALYSIS REPORT")
print("=" * 60)

print("\n1. JOB INFORMATION")
print("-" * 40)
print("Job Title:", result["job_title"])

print("\n2. EXTRACTED RESUME SKILLS")
print("-" * 40)

for skill in result["resume_skills"]:
    print("-", skill)

skill_analysis = result["skill_analysis"]

print("\n3. REQUIRED SKILL ANALYSIS")
print("-" * 40)
print("Required Skills:", skill_analysis["required_skills"])
print("Matched Skills:", skill_analysis["required_matched"])
print("Missing Skills:", skill_analysis["required_missing"])
print("Required Coverage:", skill_analysis["required_coverage"], "%")

print("\n4. PREFERRED SKILL ANALYSIS")
print("-" * 40)
print("Preferred Skills:", skill_analysis["preferred_skills"])
print("Matched Skills:", skill_analysis["preferred_matched"])
print("Missing Skills:", skill_analysis["preferred_missing"])
print("Preferred Coverage:", skill_analysis["preferred_coverage"], "%")

print("\n5. ADDITIONAL RESUME SKILLS")
print("-" * 40)

for skill in skill_analysis["additional_resume_skills"]:
    print("-", skill)

print("\n6. SEMANTIC ANALYSIS")
print("-" * 40)
print(
    "Cosine Similarity:",
    result["semantic_analysis"]["cosine_similarity"]
)

print("\n" + "=" * 60)
print("ANALYSIS COMPLETED")
print("=" * 60)
