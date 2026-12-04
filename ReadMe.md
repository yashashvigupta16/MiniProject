# AlgoMind — AI-Powered Resume Intelligence & Semantic Ranking Platform

An intelligent resume analysis and candidate ranking platform that uses Natural Language Processing (NLP), Machine Learning (ML), semantic similarity, and data-driven evaluation to improve the resume screening process.

**Project Status:** Active Development  
**Current Phase:** ML Engine Complete · Frontend UI Complete · Backend Integration Complete 
**Development Approach:** Modular, test-driven, local-first architecture  
**Test Coverage:** 157 tests passing

---

## 1. Project Overview

Recruitment processes often involve reviewing hundreds of resumes for a single job opening. Traditional resume screening methods frequently depend on manual review or basic keyword matching.

These methods have several limitations:

- Relevant candidates can be overlooked because they use different terminology.
- Keyword-based systems may fail to understand the context of a candidate's experience.
- Recruiters spend considerable time manually comparing resumes.
- Candidates often struggle to identify the skills they lack for a particular job.
- Traditional matching systems may not provide transparent explanations for their results.

To address these problems, we are developing an AI-powered Resume Intelligence Platform that combines document processing, NLP, semantic embeddings, skill extraction, skill matching, and machine-learning-based ranking into one shared intelligence engine supporting both job seekers and recruiters.

---

## 2. Project Objectives

1. Automatically extract meaningful information from PDF, DOCX, and TXT resumes.
2. Clean and structure unformatted resume text.
3. Identify important resume sections such as skills, education, experience, and projects.
4. Extract and normalize technical and domain skills.
5. Understand semantic relationships between resumes and job descriptions.
6. Calculate required and preferred skill coverage.
7. Identify missing skills, weakly matched skills, and additional candidate skills.
8. Rank candidates against a job description using a learning-to-rank model.
9. Generate structured learning roadmaps and recommend relevant courses and learning resources.
10. Provide explainable results, progress tracking, and PDF/shortlist exports through an accessible web interface.

---

## 3. Platform Modes

The platform supports two major workflows backed by a shared intelligence engine.

### 3.1 Candidate Mode

Candidate Mode is designed for individuals evaluating their resumes against target roles and tracking skill readiness over time.

**Workflow & Implemented Capabilities:**

1. **Authentication & Profile Management:** Sign in or create an account and maintain personal, educational, and career details.
2. **Workspace (Resume & Job Match):** Upload a PDF, DOCX, or TXT resume (or paste text) alongside a target job description.
3. **Resume Intelligence & Matching:** Extract text and skills, compute required/preferred skill coverage, semantic similarity, and multi-dimensional alignment scores (Semantic, Skills, Projects, Education, Experience).
4. **Dashboard & Progress Tracking:** Monitor total analyses, average/best match scores, a skill match progress timeline chart, and prioritized skills to learn.
5. **My Analyses & Explainability:** Inspect full analysis history, role rankings by alignment percentage, dimensional score breakdowns, matched/missing/weakly matched skills, AI explanations, and exportable PDF reports.
6. **Interactive Learning Roadmap:** Generate a 3-stage (Beginner, Intermediate, Advanced) task tracker and weekly learning plan with curated learning links to close skill gaps.
7. **Resume Library & Saved Roles:** Maintain a history of all analyzed resume-JD pairs and organize target roles in a prioritized sequence.

### 3.2 Recruiter Mode

Recruiter Mode is designed for recruiters evaluating multiple candidates against a single job description.

**Planned & Engine-Ready Workflow:**

1. Enter or upload a job description.
2. Upload multiple resumes in batch.
3. Process all resumes through the shared intelligence engine.
4. Extract and compare candidate profiles and skill matrices.
5. Generate candidate features.
6. Rank candidates using compatibility scoring and a learning-to-rank model.
7. Display ranking explanations.
8. Export a candidate shortlist (JSON / CSV).

---

## 4. System Architecture

The project follows a modular, decoupled 3-tier architecture connecting the web frontend to the Python intelligence engine via a FastAPI REST layer.

```text
                        USER
                         |
          -------------------------------
          |                             |
     Candidate Mode               Recruiter Mode
          |                             |
          -------------------------------
                         |
                     FRONTEND
          HTML5 / CSS3 / Vanilla JS SPA
          (Client-side PDF.js & Mammoth)
                         |
                    REST API (JSON)
                         |
                     BACKEND
                     FastAPI
                         |
             SHARED INTELLIGENCE ENGINE
                         |
        -----------------------------------
        |                |                |
    Document        NLP / Skill       Semantic
    Processing      Extraction        Matching
        |                |                |
        -----------------------------------
                         |
                FEATURE ENGINEERING
                         |
          -------------------------------
          |                             |
    Candidate Analysis           Candidate Ranking
    & Gap Roadmap                (LambdaMART)
          |                             |
          -------------------------------
                         |
                LEARNING RESOURCES
                         |
                     ChromaDB
                         |
             PERSISTENCE & EXPORTS
          SQLite / LocalStorage / PDF & JSON
