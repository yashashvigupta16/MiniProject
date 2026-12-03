# AI-Powered Resume Intelligence & Semantic Ranking Platform

An intelligent resume analysis and candidate ranking platform that uses Natural Language Processing (NLP), Machine Learning (ML), semantic similarity, and data-driven evaluation to improve the resume screening process.

**Project Status:** Active Development  
**Current Phase:** Backend Foundation & ML Engine Development  
**Development Approach:** Modular, test-driven, local-first architecture

---

## 1. Project Overview

Recruitment processes often involve reviewing hundreds of resumes for a single job opening. Traditional resume screening methods frequently depend on manual review or basic keyword matching.

These methods have several limitations:

- Relevant candidates can be overlooked because they use different terminology.
- Keyword-based systems may fail to understand the context of a candidate's experience.
- Recruiters spend considerable time manually comparing resumes.
- Candidates often struggle to identify the skills they lack for a particular job.
- Traditional matching systems may not provide transparent explanations for their results.

To address these problems, we are developing an AI-powered Resume Intelligence Platform.

The platform combines document processing, NLP, semantic embeddings, skill extraction, skill matching, and machine-learning-based ranking into one shared intelligence engine.

It is designed to support both job seekers and recruiters.

## 2. Project Objectives

The primary objectives are:

1. Automatically extract meaningful information from PDF and DOCX resumes.
2. Clean and structure unformatted resume text.
3. Identify important resume sections such as skills, education, experience, and projects.
4. Extract and normalize technical skills.
5. Understand semantic relationships between resumes and job descriptions.
6. Calculate required and preferred skill coverage.
7. Identify missing skills and additional candidate skills.
8. Rank candidates against a job description using a learning-to-rank model.
9. Recommend relevant courses and learning resources.
10. Provide explainable results through an accessible user interface.

## 3. Platform Modes

The platform will support two major workflows using a shared intelligence engine.

### 3.1 Candidate Mode

Candidate Mode is designed for individuals who want to evaluate their resumes against a target job.

**Planned workflow:**

1. Upload a resume.
2. Enter or upload a target job description.
3. Extract resume information.
4. Identify technical skills and relevant experience.
5. Calculate semantic similarity.
6. Calculate required and preferred skill coverage.
7. Identify missing skills.
8. Generate a compatibility report.
9. Recommend learning resources to address skill gaps.

**Expected output:**

- Resume analysis report
- Semantic similarity score
- Required skill coverage
- Preferred skill coverage
- Matched skills
- Missing skills
- Additional skills
- Suggested learning resources

### 3.2 Recruiter Mode

Recruiter Mode is designed for recruiters who need to evaluate multiple candidates against one job description.

**Planned workflow:**

1. Enter or upload a job description.
2. Upload multiple resumes.
3. Process all resumes through the shared intelligence engine.
4. Extract and compare candidate information.
5. Generate candidate features.
6. Rank candidates using a machine-learning-based ranking model.
7. Display ranking explanations.
8. Export a shortlist.

**Expected output:**

- Ranked candidate list
- Candidate comparison
- Relevant skill coverage
- Semantic similarity
- Ranking explanations
- Shortlist export

Both modes will share the same resume-processing and intelligence components.

---

## 4. System Architecture

The project follows a modular architecture.

```text
                  USER
                    |
          ----------------------
          |                    |
     Candidate Mode       Recruiter Mode
          |                    |
          ----------------------
                    |
              FRONTEND
               Streamlit
                    |
                FastAPI
                    |
          SHARED INTELLIGENCE
                 ENGINE
                    |
       ---------------------------
       |            |            |
   Document      NLP / Skill   Semantic
   Processing    Extraction    Matching
       |            |            |
       ---------------------------
                    |
             FEATURE ENGINEERING
                    |
          -----------------------
          |                     |
    Candidate Analysis     Candidate Ranking
    Skill Gap Analysis     LambdaMART
          |                     |
          -----------------------
                    |
           LEARNING RESOURCES
                    |
               ChromaDB
                    |
              FINAL RESULTS
```

### Major architectural components

**Frontend — Streamlit**

Provides the user interface for Candidate Mode and Recruiter Mode.

**Backend — FastAPI**

Will handle API requests, validation, communication between the frontend and intelligence engine, and response generation.

**Core Processing Engine**

Responsible for document parsing, text cleaning, section extraction, and job description processing.

**ML Engine**

Responsible for skill extraction, normalization, semantic representation, skill matching, feature generation, and candidate ranking.

**Data Layer**

Stores datasets, annotations, reference data, and application metadata.

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX document processing |
| FastAPI | Backend API |
| Streamlit | Frontend interface |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Sentence Transformers | Semantic text embeddings |
| Scikit-learn | ML utilities and evaluation |
| spaCy | Custom NLP and skill extraction |
| LightGBM | Learning-to-rank model |
| ChromaDB | Learning resource retrieval |
| SQLite | Initial metadata storage |
| Pytest | Automated testing |
| Docker | Future containerization |

### Current ML model

**Model:** `sentence-transformers/all-MiniLM-L6-v2`

This is a pretrained Sentence Transformer model.

It converts text into numerical embeddings so that semantic similarity can be calculated using cosine similarity.

We are currently using the pretrained model for inference. We have not fine-tuned it or trained it ourselves.

---

## 6. Project Directory Structure

The current project structure is organized into separate modules.

```text
resume-intelligence-platform/
│
├── frontend/
│   └── app.py
│
├── backend/
│   ├── main.py
│   └── schemas/
│
├── core/
│   ├── __init__.py
│   │
│   ├── parser/
│   │   ├── __init__.py
│   │   ├── resume_parser.py
│   │   ├── job_parser.py
│   │   ├── exceptions.py
│   │   └── resume_pipeline.py
│   │
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   └── text_cleaner.py
│   │
│   └── section_extraction/
│       ├── __init__.py
│       └── section_extractor.py
│
├── ml_engine/
│   ├── onet_reference.py
│   ├── skill_normalizer.py
│   ├── skill_extractor.py
│   └── skill_matcher.py
│
├── data/
│   ├── raw/
│   │   ├── resumes/
│   │   └── job_descriptions/
│   │
│   ├── processed/
│   │
│   ├── annotations/
│   │
│   ├── schemas/
│   │
│   ├── samples/
│   │
│   └── external/
│       └── onet/
│           └── software_skills.csv
│
├── tests/
│   ├── test_resume_parser.py
│   ├── test_text_cleaner.py
│   ├── test_section_extractor.py
│   ├── test_resume_pipeline.py
│   ├── test_job_parser.py
│   ├── test_dataset_schema.py
│   ├── test_job_dataset_schema.py
│   ├── test_relevance_dataset.py
│   ├── test_skill_annotations.py
│   ├── test_course_dataset.py
│   ├── test_onet_reference.py
│   ├── test_skill_normalizer.py
│   ├── test_skill_extractor.py
│   └── test_skill_matcher.py
│
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

**Note:** `semantic_matcher.py` and its standalone test script are the next files being added to the ML engine. The directory tree above should be updated once those files are committed.

---

## 7. Implemented Features

The following components have been implemented and tested during development.

### 7.1 Resume Document Parser

**File:** `core/parser/resume_parser.py`

The resume parser supports:

- PDF documents
- DOCX documents
- File type validation
- File signature validation
- Empty file detection
- Maximum file size validation
- PDF text extraction
- DOCX paragraph extraction
- DOCX table extraction
- Basic document metadata

The current maximum supported upload size is 5 MB.

The parser also detects PDFs that appear to contain scanned images and raises an OCR-required error.

OCR support itself has not yet been implemented.

### 7.2 Custom Exception Handling

**File:** `core/parser/exceptions.py`

Custom exceptions have been created:

- `ResumeParsingError`
- `InvalidFileError`
- `EmptyResumeError`
- `OCRRequiredError`

These exceptions help identify and handle document-processing errors consistently.

### 7.3 Text Preprocessing

**File:** `core/preprocessing/text_cleaner.py`

The text-cleaning module performs:

- Unicode normalization
- Newline standardization
- Null-character removal
- Tab replacement
- Extra-space removal
- Blank-line normalization
- Whitespace trimming

It also preserves important technical terms such as:

- C++
- C#
- .NET
- Python 3.11

This is important because technical symbols should not be accidentally removed during preprocessing.

### 7.4 Resume Section Extraction

**File:** `core/section_extraction/section_extractor.py`

The section extractor identifies and separates common resume sections.

Currently supported sections include:

- Professional Summary
- Skills
- Experience
- Education
- Projects
- Certifications
- Other

It supports multiple heading variations, such as:

- Technical Skills
- Core Skills
- Academic Background
- Professional Experience
- Career Objective

The extractor also supports numbered headings and inline heading formats.

### 7.5 Integrated Resume Processing Pipeline

**File:** `core/parser/resume_pipeline.py`

The integrated pipeline connects document parsing and section extraction.

**Processing flow:**

```text
Resume File
     |
     v
File Validation
     |
     v
PDF / DOCX Extraction
     |
     v
Text Cleaning
     |
     v
Section Extraction
     |
     v
Structured Resume Output
```

The pipeline returns:

- Filename
- File type
- Raw text
- Cleaned text
- Extracted sections
- Document metadata
- Processing status

### 7.6 Job Description Parser

**File:** `core/parser/job_parser.py`

The job description parser extracts structured information from job descriptions.

Currently supported fields include:

- Job title
- Required skills
- Preferred skills
- Education requirements
- Experience requirements
- Responsibilities

It supports standalone and inline headings, skill-list splitting, and duplicate skill removal.

### 7.7 Dataset Schemas

The project includes JSON schemas for:

- Resume records
- Job description records
- Resume-job relevance records
- Skill annotations
- Course records

Sample datasets have also been created to validate the structure.

The relevance samples currently use synthetic labels. These are development examples and must not be treated as real recruitment judgments.

### 7.8 O*NET Reference Integration

**File:** `ml_engine/onet_reference.py`

We have integrated an O*NET software-skills reference dataset.

The original CSV contains:

- 31,821 records
- 7 original columns
- 923 unique occupations
- 8,753 unique software workplace examples

The dataset has been preprocessed into a standardized CSV file.

The reference module currently supports:

- Searching software names
- Finding associated occupations
- Retrieving hot technologies
- Retrieving in-demand software
- Finding software associated with an occupation

O*NET is used as an occupational software reference. Its associations do not prove that a particular candidate possesses a skill.

### 7.9 Skill Normalization

**File:** `ml_engine/skill_normalizer.py`

The skill normalizer maps different representations of the same skill to a canonical name.

Examples:

| Input | Normalized output |
|---|---|
| py | Python |
| python programming | Python |
| ML | Machine Learning |
| DL | Deep Learning |
| sklearn | Scikit-learn |
| tf | TensorFlow |
| torch | PyTorch |
| postgres | PostgreSQL |

It also removes empty and duplicate skills while preserving their order.

### 7.10 Skill Extraction

**File:** `ml_engine/skill_extractor.py`

The current skill extractor uses a manually maintained vocabulary and regular-expression-based matching.

It can identify skills such as:

- Python
- Java
- JavaScript
- Machine Learning
- Deep Learning
- Scikit-learn
- TensorFlow
- PyTorch
- Pandas
- NumPy
- SQL
- PostgreSQL
- Docker
- Kubernetes
- Git
- GitHub
- AWS
- Azure
- FastAPI
- Flask
- Django
- React

**Current limitation:** This is dictionary-based keyword extraction, not a trained NLP model. It can miss unknown skills and may identify terms without understanding their context.

A custom spaCy NER-based skill extraction model is planned.

### 7.11 Skill Matching

**File:** `ml_engine/skill_matcher.py`

The skill matcher compares resume skills with job requirements.

It separately handles:

- Required skills
- Preferred skills
- Matched skills
- Missing skills
- Additional resume skills

It calculates required and preferred skill coverage percentages.

This gives us a transparent way to identify skill gaps rather than relying on a single similarity score.

### 7.12 Semantic Similarity — Initial Implementation

**Planned file:** `ml_engine/semantic_matcher.py`

We have installed Sentence Transformers version 6.3.0 and successfully tested the pretrained model:

`sentence-transformers/all-MiniLM-L6-v2`

The initial experiment converted resume text and a job description into embeddings and calculated cosine similarity.

**First experiment result:**

| Metric | Result |
|---|---:|
| Similarity score | 0.5607 |
| Similarity percentage | 56.07% |

This is an initial experimental result, not a validated candidate compatibility score.

The model has not been fine-tuned on our project dataset.

The next step is to compare semantically similar and unrelated resume-job examples.

---

## 8. Current Testing Status

Testing is being performed module by module using Pytest.

The test suites cover:

- Resume parsing
- Text cleaning
- Section extraction
- Resume pipeline integration
- Job description parsing
- Dataset schema validation
- Relevance dataset validation
- Skill annotation validation
- Course dataset validation
- O*NET reference integration
- Skill normalization
- Skill extraction
- Skill matching

**Last reported test milestone:**

<pre>
106 test cases passed
</pre>

The test count represents the last full-suite result reported during development. New tests will be added as additional modules are implemented.

### Running the tests

Activate the virtual environment and run:

```powershell
python -m pytest tests/ -v
```

Using `python -m pytest` helps ensure that Python uses the project's active environment and import path.

---

## 9. Machine Learning Development Roadmap

The project is being developed in stages.

### Stage 1 — Rule-Based Intelligence

**Status: Implemented foundation**

- Resume parsing
- Text preprocessing
- Section extraction
- Job description parsing
- Skill normalization
- Dictionary-based skill extraction
- Skill matching

### Stage 2 — Semantic Intelligence

**Status: Initial experiment completed; validation pending**

- Sentence Transformer integration
- Resume embeddings
- Job description embeddings
- Cosine similarity
- Semantic matching experiments
- Comparison against keyword-based matching

### Stage 3 — Custom Skill Extraction

**Status: Planned**

We plan to develop a custom spaCy Named Entity Recognition model.

The model will be trained on annotated resume text to identify technical skills and relevant entities.

Evaluation will include:

- Precision
- Recall
- F1-score

### Stage 4 — Feature Engineering

**Status: Planned**

We will combine several candidate-job relevance features:

- Semantic similarity
- Required skill coverage
- Preferred skill coverage
- Relevant experience
- Projects
- Education
- Certifications

These features will support explainable candidate evaluation.

### Stage 5 — Learning-to-Rank

**Status: Planned**

We plan to use LightGBM LambdaMART for Recruiter Mode.

The model will learn to rank candidates for a particular job.

We will compare:

1. Keyword-based baseline
2. Semantic similarity baseline
3. LightGBM LambdaMART

Evaluation metrics will include:

- NDCG@5
- NDCG@10
- Mean Reciprocal Rank (MRR)
- Precision@K

A meaningful ranking model requires relevance-labeled resume-job pairs. Synthetic labels will be used only for development until suitable human-reviewed judgments are available.

### Stage 6 — Learning Resource Recommendation

**Status: Planned**

We will build a course retrieval system using embeddings and ChromaDB.

It will recommend relevant learning resources based on missing skills.

### Stage 7 — Full Application Integration

**Status: Planned**

- FastAPI endpoints
- Streamlit interface
- Candidate Mode
- Recruiter Mode
- Candidate comparison
- Export functionality
- Database integration

### Stage 8 — Production Readiness

**Status: Planned**

- Complete automated testing
- Error handling
- Privacy safeguards
- Fairness evaluation
- Docker integration
- Deployment preparation

---

## 10. Division of Work — Three Team Members

The project is divided into three major responsibility areas to allow parallel development without creating unnecessary overlap.

### Team Member 1 — Somya Goyal

**Primary Responsibility: NLP, Resume Intelligence & Dataset Development**

Somya will focus on extracting useful information from resumes and developing the NLP components.

Responsibilities:

1. Understand and improve resume section extraction.
2. Expand the technical skill vocabulary.
3. Develop the custom spaCy NER skill extraction model.
4. Prepare and annotate skill training data.
5. Evaluate skill extraction using precision, recall, and F1-score.
6. Improve skill normalization and entity recognition.
7. Help validate resume and job description datasets.
8. Research and organize reliable skill reference data.

**Expected deliverables:**

- Improved NLP pipeline
- Annotated skill dataset
- Custom skill extraction model
- Skill extraction evaluation report
- Updated skill vocabulary and normalization rules

### Team Member 2 — Shivangi Goel

**Primary Responsibility: Semantic Intelligence & Machine Learning**

Shivangi will focus on semantic understanding and the ML ranking components.

Responsibilities:

1. Develop the Sentence Transformer semantic matcher.
2. Generate resume and job description embeddings.
3. Implement cosine similarity calculations.
4. Conduct semantic matching experiments.
5. Compare keyword matching with semantic matching.
6. Prepare resume-job relevance datasets with human-reviewed labels.
7. Perform feature engineering for candidate ranking.
8. Develop the LightGBM LambdaMART model.
9. Evaluate ranking using NDCG, MRR, and Precision@K.
10. Document model performance and limitations.

**Expected deliverables:**

- Semantic matching module
- Embedding generation pipeline
- Model comparison report
- Relevance-labeled dataset
- Feature engineering module
- Trained and evaluated ranking model

### Team Member 3 — Yashashvi Gupta

**Primary Responsibility: Backend, Application Integration & System Development**

Yashashvi will focus on turning the individual components into a working application.

Responsibilities:

1. Develop FastAPI backend endpoints.
2. Define API request and response schemas.
3. Integrate the resume processing pipeline.
4. Integrate the NLP and ML modules.
5. Develop Candidate Mode workflows.
6. Develop Recruiter Mode workflows.
7. Integrate SQLite for initial application metadata.
8. Integrate ChromaDB for course retrieval.
9. Develop the Streamlit interface in coordination with the team.
10. Implement result presentation and shortlist export.
11. Perform API integration testing.
12. Prepare Docker configuration.

**Expected deliverables:**

- FastAPI backend
- Integrated application workflows
- Streamlit interface
- Database integration
- Course recommendation integration
- Export functionality
- Docker configuration

### Team Responsibility Summary

| Work Area | Somya Goyal | Shivangi Goel | Yashashvi Gupta |
|---|---|---|---|
| Resume NLP | Lead | Support | Integration |
| Skill extraction | Lead | Support | Integration |
| Skill annotations | Lead | Support | — |
| Semantic matching | Support | Lead | Integration |
| Embeddings | — | Lead | Integration |
| Feature engineering | Support | Lead | Integration |
| LambdaMART | — | Lead | Integration |
| FastAPI | — | Support | Lead |
| Streamlit | — | Support | Lead |
| Database | — | — | Lead |
| Course retrieval | Support | Support | Integration |
| Testing | Shared | Shared | Shared |
| Documentation | Shared | Shared | Shared |

**Important collaboration rule:** Each member should develop their assigned modules independently, but all modules must follow agreed input/output formats. Integration and testing should be performed together.

---

## 11. Integration Contracts

To avoid integration problems, the team should use common data structures.

### Resume processing output

```python
{
    "filename": "resume.pdf",
    "file_type": "pdf",
    "raw_text": "...",
    "cleaned_text": "...",
    "sections": {
        "summary": "...",
        "skills": "...",
        "experience": "...",
        "education": "...",
        "projects": "...",
        "certifications": "...",
        "other": "..."
    },
    "metadata": {},
    "status": "success"
}
```

### Skill matching output

```python
{
    "required_skills": [],
    "required_matched": [],
    "required_missing": [],
    "required_coverage": 0.0,
    "preferred_skills": [],
    "preferred_matched": [],
    "preferred_missing": [],
    "preferred_coverage": 0.0,
    "additional_resume_skills": []
}
```

### Semantic matching output

```python
{
    "similarity_score": 0.0,
    "similarity_percentage": 0.0
}
```

These structures provide a common contract between modules. If a member changes an output format, they should inform the rest of the team before integration.

---

## 12. Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- Git
- Internet connection for initial pretrained model download

### Step 1 — Clone the repository

```powershell
git clone https://github.com/yashashvigupta16/MiniProject
cd resume-intelligence-platform
```

### Step 2 — Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3 — Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4 — Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 5 — Verify the installation

```powershell
python -c "import pymupdf, docx, fastapi, streamlit, pytest, sentence_transformers; print('Environment ready')"
```

### Step 6 — Run tests

```powershell
python -m pytest tests/ -v
```

**Note:** The complete application is not yet ready to launch. The frontend and backend integration stages are still under development.

---

## 13. Important Design Decisions

### 13.1 Local-First Processing

The project is designed to process resumes locally wherever practical.

This reduces unnecessary exposure of personal resume information to external services.

### 13.2 Modular Architecture

Each component is developed independently.

This makes the system easier to test, maintain, improve, and integrate.

### 13.3 Hybrid Intelligence

We are not relying on one algorithm for every task.

The platform combines:

- Rule-based document processing
- Dictionary-based skill extraction
- NLP-based entity extraction (planned)
- Pretrained semantic embeddings
- Transparent skill coverage calculations
- Supervised learning-to-rank (planned)

Each method serves a different purpose.

### 13.4 Explainability

A single score is not sufficient to explain why a candidate is relevant.

The platform should show matched skills, missing skills, semantic relevance, and ranking explanations.

### 13.5 Fairness and Privacy

The system is intended to support human decision-making, not automatically reject or hire candidates.

Protected attributes and irrelevant personal information should not be used as ranking features.

Resume data should be handled securely, with appropriate consent, access controls, and retention policies.

---

## 14. Current Limitations

The project is under active development. The following limitations are known:

1. The skill extractor currently uses keyword and dictionary matching.
2. OCR for scanned resumes has not been implemented.
3. Semantic similarity has only been tested on an initial example.
4. Semantic similarity is not equivalent to candidate qualification.
5. The custom spaCy NER model has not yet been trained.
6. LambdaMART has not yet been trained.
7. Relevance samples currently contain synthetic labels.
8. Course recommendation is not yet integrated.
9. FastAPI and Streamlit workflows are not yet complete.
10. Production deployment and Docker integration are pending.

These limitations will be addressed in subsequent development stages.

---

## 15. Future Scope

Potential future improvements include:

- OCR support for scanned resumes
- Fine-tuning semantic models if sufficient labeled data becomes available
- Better experience and project relevance extraction
- Explainable candidate ranking
- Personalized learning paths
- Resume improvement suggestions
- Multi-job candidate search
- Recruiter analytics dashboard
- Candidate comparison reports
- Secure user accounts and persistent history
- Docker-based deployment
- Continuous model evaluation and monitoring

---

## 16. Project Development Philosophy

Our development approach follows these principles:

1. Build small, independent modules.
2. Test each module before integration.
3. Keep data formats consistent.
4. Compare ML models against simple baselines.
5. Never claim model accuracy without proper evaluation.
6. Keep synthetic and real-world labels clearly separated.
7. Prefer explainable outputs over unexplained scores.
8. Protect candidate data and preserve human oversight.

---

## 17. Final Project Vision

The ultimate goal is to build a unified Resume Intelligence Platform that helps candidates understand their job readiness while helping recruiters identify relevant candidates more efficiently.

Rather than relying exclusively on keyword matching, the platform aims to combine structured resume information, semantic understanding, skill analysis, and learning-to-rank algorithms.

The result will be a modular, explainable, and data-driven recruitment intelligence system.

---

**Project:** AI-Powered Resume Intelligence & Semantic Ranking Platform  
**Development Status:** In Progress  
**Core Approach:** NLP + Machine Learning + Semantic Search + Explainable Ranking  
**Team:** Somya Goyal | Yashashvi Gupta | Shivangi Goel
