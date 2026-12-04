# AlgoMind — AI-Powered Resume Intelligence & Semantic Ranking Platform

An intelligent resume analysis and candidate ranking platform that uses Natural Language Processing (NLP), Machine Learning (ML), semantic similarity, and data-driven evaluation to improve the resume screening process.

**Project Status:** Active Development  
<<<<<<< HEAD
**Current Phase:** Core Parsing & ML Engine Complete · Standalone HTML Candidate UI Prototype · FastAPI Backend & PostgreSQL Integration Next  
=======
**Current Phase:** ML Engine Complete · Frontend UI Complete · Backend Integration Complete 
>>>>>>> e7809a8eb5c60678aab22c0cbd945716e7943129
**Development Approach:** Modular, test-driven, local-first architecture  
**Test Coverage:** 157 tests across 19 test modules (125 offline unit/schema tests + 32 semantic/integration tests requiring `all-MiniLM-L6-v2`)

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
<<<<<<< HEAD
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

**Frontend — HTML/JS Prototype (Current) & Streamlit (Planned)**

A standalone HTML/CSS/JS Candidate Mode prototype (`frontend/AlgoMind – Resume and job match.html`) currently provides the interactive UI using browser `localStorage` and client-side file parsing. Production integration will connect the UI to the FastAPI backend.

**Backend — FastAPI**

Will handle API requests, validation, PostgreSQL persistence, communication between the frontend and intelligence engine, and response generation (`backend/main.py` is currently an empty placeholder; see `backend/README_FASTAPI.md` for the API plan).

**Core Processing Engine**

Responsible for document parsing, text cleaning, section extraction, and job description processing.

**ML Engine**

Responsible for skill extraction, normalization, semantic representation, skill matching, feature generation, and candidate ranking.

**Data Layer**

PostgreSQL for persistent relational application data (users, resumes, job descriptions, analyses, saved roles, and rankings), alongside local datasets, annotations, and reference files.

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX document processing |
| FastAPI | Backend API (planned) |
| HTML / CSS / JS | Current standalone Candidate Mode UI prototype |
| Streamlit | Planned frontend interface |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Sentence Transformers | Semantic text embeddings |
| Scikit-learn | ML utilities and evaluation |
| spaCy | Custom NLP and skill extraction (planned) |
| LightGBM | Learning-to-rank model (planned) |
| ChromaDB | Learning resource retrieval (planned) |
| PostgreSQL | Primary relational database (in progress) |
| Pytest | Automated testing |
| Docker | Future containerization |

### Current ML Model

**Model:** `sentence-transformers/all-MiniLM-L6-v2`

This is a pretrained Sentence Transformer model (384-dimensional embeddings).

It converts text into numerical embeddings so that semantic similarity can be calculated using cosine similarity.

We are currently using the pretrained model for inference. We have not fine-tuned it or trained it ourselves.

**Alternative model available:** `sentence-transformers/all-mpnet-base-v2` (768-dimensional, higher quality, slower)

---

## 6. Project Directory Structure

The current project structure is organized into separate modules.

```text
MiniProject/
│
├── frontend/
│   └── AlgoMind – Resume and job match.html
│
├── backend/
│   ├── main.py                  # Placeholder (0 bytes) — FastAPI app to be implemented
│   └── README_FASTAPI.md        # Planned API endpoints, schemas & structure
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
│   ├── __init__.py
│   ├── onet_reference.py
│   ├── skill_normalizer.py
│   ├── skill_extractor.py
│   ├── skill_matcher.py
│   ├── skill_vocabulary.py
│   ├── semantic_matcher.py
│   ├── compatibility_scorer.py
│   ├── skill_gap_analyzer.py
│   ├── resume_job_analyzer.py
│   └── batch_analyzer.py
│
├── data/
│   ├── processed/
│   │   └── onet_software_skills.csv
│   │
│   ├── annotations/
│   │   └── skill_annotations.jsonl
│   │
│   ├── schemas/
│   │   ├── resume.schema.json
│   │   ├── job.schema.json
│   │   ├── relevance.schema.json
│   │   ├── skill_annotation.schema.json
│   │   └── course.schema.json
│   │
│   ├── samples/
│   │   ├── resumes.jsonl
│   │   ├── job_descriptions.jsonl
│   │   ├── resume_job_relevance.jsonl
│   │   └── courses.jsonl
│   │
│   └── external/
│       └── onet/
│           └── software_skills.csv
│
├── tests/
│   ├── __init__.py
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
│   ├── test_skill_matcher.py
│   ├── test_semantic_matcher.py
│   ├── test_compatibility_scorer.py
│   ├── test_skill_gap_analyzer.py
│   ├── test_resume_job_analyzer.py
│   └── test_batch_analyzer.py
│
├── inspect_onet.py
├── inspect_onet_quality.py
├── preprocess_onet.py
├── test_resume_job_analyzer.py
├── requirements.txt
├── .gitignore
├── .env.example
└── ReadMe.md
```

**Note:** Core parsing and ML Engine modules (including Recruiter Mode `batch_analyzer.py`) are implemented. FastAPI backend implementation, PostgreSQL database integration, and wiring the frontend to the backend are the next major milestones.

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

### 7.10 Skill Vocabulary (Consolidated & Expanded)

**File:** `ml_engine/skill_vocabulary.py`

A single source of truth for **all skills** recognized by the platform — covering both technical and non-technical roles. Replaces duplicate vocabularies previously in `skill_extractor.py` and `job_parser.py`.

Contains **650+ canonical skills** organized into **37 categories** across 8 domains:

**Technical / Engineering (10 categories, ~200 skills)**
- **Programming Languages** (23): Python, Java, JavaScript, TypeScript, C++, C#, Go, Rust, R, SQL, HTML, CSS, Scala, Kotlin, Swift, PHP, Ruby, MATLAB, Perl, Shell Scripting, Bash, PowerShell, VBA
- **ML/AI Frameworks** (19): Machine Learning, Deep Learning, Scikit-learn, TensorFlow, PyTorch, Keras, XGBoost, LightGBM, CatBoost, Hugging Face Transformers, LangChain, LlamaIndex, OpenCV, NLTK, spaCy, Computer Vision, NLP, Reinforcement Learning, MLOps
- **Data Science Tools** (19): Pandas, NumPy, Matplotlib, Seaborn, Plotly, SciPy, Statsmodels, Jupyter, JupyterLab, Apache Spark, Hadoop, Kafka, Airflow, Databricks, Hive, Presto, Trino, Dask, Ray
- **Databases** (17): PostgreSQL, MySQL, SQLite, MongoDB, Redis, Elasticsearch, Cassandra, DynamoDB, BigQuery, Snowflake, Redshift, Oracle, SQL Server, MariaDB, Firebase, Couchbase, Neo4j
- **Cloud Platforms** (9): AWS, Azure, GCP, Google Cloud Platform, IBM Cloud, Oracle Cloud, DigitalOcean, Linode, Vultr
- **DevOps Tools** (23): Docker, Kubernetes, Git, GitHub, GitLab, Bitbucket, Jenkins, GitHub Actions, GitLab CI, CircleCI, Travis CI, Terraform, Ansible, Chef, Puppet, Prometheus, Grafana, Datadog, New Relic, ELK Stack, Helm, ArgoCD, Flux
- **Web Frameworks** (16): FastAPI, Flask, Django, React, Vue.js, Next.js, Node.js, Express.js, Spring Boot, .NET Core, Angular, Svelte, Remix, Astro, Nuxt.js, Gatsby
- **Mobile Development** (9): React Native, Flutter, Swift, Kotlin, Xamarin, Ionic, Android Development, iOS Development, Objective-C
- **Embedded Systems** (12): C, C++, Embedded Linux, RTOS, Microcontrollers, ARM, FPGA, VHDL, Verilog, IoT, MQTT, Modbus
- **Security Skills** (14): Cybersecurity, Network Security, Application Security, Penetration Testing, Vulnerability Assessment, SIEM, IAM, OAuth, SAML, Zero Trust, Cryptography, Security Auditing, Incident Response, Threat Modeling

**Business & Management (4 categories, ~80 skills)**
- **Project Management** (20): Project Management, Agile, Scrum, Kanban, Waterfall, PRINCE2, PMP, Jira, Confluence, Asana, Trello, Monday.com, Notion, Risk Management, Stakeholder Management, Resource Planning, Sprint Planning, Retrospectives, Product Backlog, Release Management
- **Product Management** (18): Product Management, Product Strategy, Product Roadmap, User Research, Product Discovery, MVP Definition, Feature Prioritization, A/B Testing, Product Analytics, User Stories, Acceptance Criteria, Go-to-Market Strategy, Product Launch, Lifecycle Management, Competitive Analysis, Market Research, OKRs, KPIs
- **Business Analysis** (17): Business Analysis, Requirements Gathering, Process Mapping, Gap Analysis, Use Cases, User Stories, Functional Specifications, Non-Functional Requirements, Stakeholder Analysis, Data Modeling, SWOT Analysis, Root Cause Analysis, Cost-Benefit Analysis, Feasibility Studies, Business Process Improvement, BPMN, UML
- **Strategy & Operations** (18): Strategic Planning, Business Strategy, Operations Management, Process Optimization, Lean Six Sigma, Continuous Improvement, Change Management, Organizational Design, Performance Management, KPI Development, Budgeting, Forecasting, P&L Management, Vendor Management, Supply Chain Management, Logistics, Inventory Management, Procurement

**Marketing & Sales (4 categories, ~80 skills)**
- **Digital Marketing** (19): Digital Marketing, SEO, SEM, Google Ads, Facebook Ads, LinkedIn Ads, Content Marketing, Email Marketing, Marketing Automation, HubSpot, Marketo, Pardot, Mailchimp, Social Media Marketing, Influencer Marketing, Affiliate Marketing, Growth Hacking, CRO, Landing Page Optimization
- **Marketing Analytics** (15): Marketing Analytics, Google Analytics, GA4, Adobe Analytics, Mixpanel, Amplitude, Attribution Modeling, Customer Segmentation, Cohort Analysis, Funnel Analysis, ROI Analysis, Marketing Mix Modeling, Campaign Analytics, Dashboard Creation, Data Visualization
- **Brand & Communications** (14): Brand Management, Brand Strategy, Copywriting, Content Strategy, Creative Direction, Public Relations, Corporate Communications, Crisis Communications, Internal Communications, Employer Branding, Event Marketing, Community Management, Social Media Management
- **Sales Skills** (26): Sales, B2B Sales, B2C Sales, Enterprise Sales, SaaS Sales, Solution Selling, Consultative Selling, SPIN Selling, Challenger Sale, Salesforce, HubSpot CRM, Pipedrive, Outreach, Salesloft, Lead Generation, Prospecting, Cold Calling, Pipeline Management, Forecasting, Negotiation, Contract Negotiation, Account Management, Customer Success, Upselling, Cross-selling, Churn Reduction

**Finance & Accounting (4 categories, ~70 skills)**
- **Finance & Accounting** (15): Financial Analysis, Financial Modeling, Valuation, DCF Modeling, Comparable Company Analysis, Precedent Transactions, LBO Modeling, Merger Modeling, Budgeting, Forecasting, Variance Analysis, FP&A, Management Reporting, Board Reporting, Investor Relations
- **Accounting** (23): Accounting, GAAP, IFRS, Financial Reporting, Month-End Close, Year-End Close, Revenue Recognition, Accounts Payable, Accounts Receivable, General Ledger, Bank Reconciliation, Fixed Assets, Depreciation, Tax Accounting, Audit, Internal Controls, SOX Compliance, ERP Systems, NetSuite, SAP, Oracle Financials, QuickBooks, Xero
- **Investment Banking** (14): Investment Banking, M&A, Capital Markets, Equity Research, Debt Capital Markets, Equity Capital Markets, IPO, Follow-on Offerings, Private Placement, Leveraged Finance, Restructuring, Due Diligence, Pitch Books, Deal Execution
- **Financial Services** (16): Risk Management, Credit Risk, Market Risk, Operational Risk, Regulatory Compliance, Basel III, CCAR, Stress Testing, Portfolio Management, Asset Management, Wealth Management, Private Equity, Venture Capital, Hedge Funds, Real Estate Finance, Structured Finance

**Human Resources (3 categories, ~60 skills)**
- **HR & Recruiting** (20): Talent Acquisition, Recruiting, Technical Recruiting, Executive Search, Sourcing, Boolean Search, LinkedIn Recruiter, ATS, Greenhouse, Lever, Workday, BambooHR, Interviewing, Behavioral Interviewing, Candidate Experience, Employer Branding, Diversity Recruiting, University Recruiting, Offer Management, Onboarding
- **HR Operations** (21): HR Operations, HRIS, Workday, ADP, Payroll, Benefits Administration, Compensation Planning, Salary Benchmarking, Equity Administration, HR Compliance, Employment Law, FMLA, ADA, EEOC, I-9 Compliance, Employee Relations, Performance Management, Succession Planning, Workforce Planning, HR Analytics, People Analytics
- **Learning & Development** (16): Learning and Development, Training Design, Instructional Design, E-Learning, LMS, Cornerstone, Docebo, Articulate, Captivate, Leadership Development, Coaching, Mentoring, Career Development, Skills Gap Analysis, Training Evaluation, Kirkpatrick Model

**Design (2 categories, ~40 skills)**
- **UI/UX Design** (21): UI Design, UX Design, Product Design, Interaction Design, User Research, Usability Testing, Wireframing, Prototyping, Figma, Sketch, Adobe XD, InVision, Framer, Principle, Design Systems, Design Tokens, Accessibility, WCAG, Information Architecture, User Flows, Journey Mapping
- **Graphic Design** (17): Graphic Design, Adobe Photoshop, Illustrator, InDesign, Creative Cloud, Brand Identity, Logo Design, Typography, Layout Design, Print Design, Packaging Design, Illustration, Motion Graphics, After Effects, Premiere Pro, Video Editing, Animation

**Operations & Supply Chain (2 categories, ~45 skills)**
- **Supply Chain** (22): Supply Chain Management, Demand Planning, Supply Planning, S&OP, Inventory Optimization, Warehouse Management, WMS, Transportation Management, TMS, Freight Forwarding, Customs Brokerage, International Trade, Incoterms, Supplier Management, Strategic Sourcing, Category Management, Contract Management, Spend Analysis, E-Procurement, Ariba, Coupa, Jaggaer
- **Manufacturing Operations** (22): Manufacturing, Lean Manufacturing, Six Sigma, Kaizen, 5S, Value Stream Mapping, Root Cause Analysis, SPC, Quality Management, ISO 9001, GMP, CAPA, FMEA, PPAP, APQP, Production Planning, Master Scheduling, MRP, ERP, SAP, Oracle, Microsoft Dynamics

**Customer-Facing (2 categories, ~35 skills)**
- **Customer Service** (20): Customer Service, Customer Support, Technical Support, Help Desk, ServiceNow, Zendesk, Freshdesk, Intercom, Ticket Management, SLA Management, Escalation Management, Knowledge Base, Self-Service, Chat Support, Phone Support, Email Support, Customer Satisfaction, NPS, CSAT, First Contact Resolution
- **Customer Success** (15): Customer Success, Account Management, Onboarding, Adoption, Renewal Management, Expansion Revenue, Health Scoring, QBR, Executive Business Reviews, Churn Prevention, Customer Advocacy, Reference Management, Gainsight, Totango, ChurnZero

**Legal & Compliance (1 category, ~22 skills)**
- **Legal & Compliance** (22): Legal, Contract Law, Corporate Law, Employment Law, Intellectual Property, Data Privacy, GDPR, CCPA, HIPAA, SOX, Regulatory Compliance, Risk Assessment, Policy Development, Legal Research, Litigation, Arbitration, Mediation, Negotiation, Due Diligence, Corporate Governance, Board Matters, Securities Law

**Healthcare & Life Sciences (1 category, ~22 skills)**
- **Healthcare** (22): Clinical Research, Clinical Trials, GCP, FDA Regulations, Medical Writing, Regulatory Affairs, Pharmacovigilance, Drug Safety, Medical Affairs, Health Economics, Outcomes Research, Real World Evidence, Biostatistics, SAS, R, CDISC, SDTM, ADaM, Electronic Data Capture, EDC, Medidata, Veeva

**Education (1 category, ~18 skills)**
- **Education** (18): Teaching, Curriculum Development, Instructional Design, E-Learning Development, LMS Administration, Canvas, Blackboard, Moodle, Assessment Design, Differentiated Instruction, Classroom Management, Student Assessment, Special Education, Adult Learning, Corporate Training, Workshop Facilitation, Public Speaking, Presentation Skills

**General Business (3 categories, ~75 skills)**
- **Soft Skills** (32): Communication, Written/Verbal Communication, Presentation Skills, Public Speaking, Leadership, Team Leadership, People Management, Mentoring, Coaching, Conflict Resolution, Negotiation, Problem Solving, Critical/Analytical/Strategic Thinking, Decision Making, Time Management, Prioritization, Organization, Adaptability, Resilience, Emotional Intelligence, Collaboration, Cross-functional Collaboration, Stakeholder Management, Influence Without Authority, Change Management, Creativity, Innovation, Continuous Learning, Growth Mindset
- **Languages** (16): English, Spanish, Mandarin, French, German, Japanese, Korean, Portuguese, Italian, Russian, Arabic, Hindi, Dutch, Swedish, Polish, Turkish
- **Certifications** (29): PMP, CSM, PSM, SAFe, PRINCE2, ITIL, CISSP, CISM, CISA, Security+, AWS/Azure/GCP Certified, CPA, CFA, FRM, CAIA, SHRM-CP/SCP, PHR/SPHR, Six Sigma Green/Black Belt, Lean Six Sigma, Google Analytics, HubSpot/Salesforce/Tableau/Power BI Certified

### 7.11 Skill Extraction

**File:** `ml_engine/skill_extractor.py`

The current skill extractor uses the consolidated vocabulary from `skill_vocabulary.py` and regular-expression-based matching.

It can identify **650+ skills** across all categories (see Skill Vocabulary above).

**Current limitation:** This is dictionary-based keyword extraction, not a trained NLP model. It can miss unknown skills and may identify terms without understanding their context.

A custom spaCy NER-based skill extraction model is planned (Stage 3).

### 7.12 Skill Matching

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

### 7.13 Semantic Similarity

**File:** `ml_engine/semantic_matcher.py`

Implemented using `sentence-transformers/all-MiniLM-L6-v2` (384-dimensional embeddings).

Converts resume text and job description into normalized embeddings and calculates cosine similarity.

**Example result:**

| Metric | Result |
|---|---:|
| Similarity score | 0.5607 |
| Similarity percentage | 56.07% |

**Features:**
- Batch encoding for efficiency
- Normalized embeddings for cosine similarity via dot product
- Input validation with clear error messages
- Configurable model name via environment variable

### 7.14 Compatibility Scoring

**File:** `ml_engine/compatibility_scorer.py`

Calculates a unified compatibility score (0-100) from three weighted components:

| Component | Default Weight | Description |
|---|---|---|
| Required Skills Coverage | 50% | Percentage of required skills matched |
| Semantic Similarity | 30% | Cosine similarity × 100 (clamped to 0-100) |
| Preferred Skills Coverage | 20% | Percentage of preferred skills matched |

**Formula:** `score = required_coverage × 0.50 + semantic_score × 0.30 + preferred_coverage × 0.20`

Weights are configurable via environment variables and must sum to 1.0.

### 7.15 Skill Gap Analysis

**File:** `ml_engine/skill_gap_analyzer.py`

Identifies missing skills with normalization-aware matching:

- Missing required skills (critical gaps)
- Missing preferred skills (growth opportunities)
- Combined deduplicated list of all missing skills
- Total missing skill count

Used for generating targeted learning recommendations.

### 7.16 Resume-Job Analysis Pipeline

**File:** `ml_engine/resume_job_analyzer.py`

Orchestrates the complete analysis workflow:

1. Extract skills from resume text
2. Parse job description (title, required/preferred skills, etc.)
3. Match skills and calculate coverage
4. Analyze skill gaps
5. Calculate semantic similarity
6. Compute weighted compatibility score
7. Return structured results with all component breakdowns

This is the main entry point for Candidate Mode analysis.

### 7.17 Batch Resume Analysis (Recruiter Mode)

**File:** `ml_engine/batch_analyzer.py`

Processes multiple resumes against a single job description, ranks candidates, and provides comparison utilities for Recruiter Mode.

**Key Features:**

| Feature | Description |
|---------|-------------|
| **Batch Processing** | Process multiple PDF/DOCX resumes in one call |
| **Candidate Profiles** | Structured extraction: skills, experience, education, projects |
| **Parallel-Ready Design** | Stateless per-candidate analysis for easy parallelization |
| **Configurable Ranking** | Custom weights for required skills, semantic similarity, preferred skills |
| **Tiebreaker Options** | Semantic similarity, required skills coverage, or preferred skills |
| **Error Resilience** | Failed parses don't stop the batch; logged and ranked last |
| **Comparison Matrix** | Skills presence/absence across all candidates |
| **Shortlist Export** | JSON, CSV, or dict format for top-N candidates |

**Main Classes:**

| Class | Purpose |
|-------|---------|
| `BatchResumeAnalyzer` | Main orchestrator for batch analysis |
| `CandidateProfile` | Extracted resume data (skills, sections, metadata) |
| `CandidateAnalysis` | Full analysis result for one candidate |
| `BatchAnalysisResult` | Complete batch result with rankings and summary |

**Workflow:**

```python
from ml_engine.batch_analyzer import BatchResumeAnalyzer

analyzer = BatchResumeAnalyzer()

# Prepare resume files
resume_files = [
    {"file_bytes": pdf_bytes_1, "filename": "alice.pdf", "candidate_id": "cand_001"},
    {"file_bytes": pdf_bytes_2, "filename": "bob.pdf", "candidate_id": "cand_002"},
    # ... more candidates
]

job_description = """
Job Title: ML Engineer
Required Skills: Python, Machine Learning, SQL
Preferred Skills: Docker, AWS
"""

# Analyze all candidates
result = analyzer.analyze_batch(resume_files, job_description)

# Access ranked candidates
for candidate in result.ranked_candidates:
    print(f"Rank {candidate.rank}: {candidate.filename} - "
          f"Score: {candidate.compatibility_analysis['compatibility_score']}")

# Generate comparison for UI
comparison = create_candidate_comparison(result.ranked_candidates)

# Export shortlist
shortlist = export_shortlist(result.ranked_candidates, top_n=5, format="json")
```

**Ranking Algorithm:**

1. Primary: Compatibility score (weighted: required skills, semantic, preferred)
2. Tiebreaker: Configurable (semantic similarity / required coverage / preferred coverage)
3. Failed parses: Ranked last with score 0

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
- Semantic matching
- Compatibility scoring
- Skill gap analysis
- Resume-job analysis pipeline
- **Batch resume analysis (Recruiter Mode)**

**Total test suite:**

<pre>
157 test cases across 19 test files
</pre>

Note: 125 offline unit/schema/parser tests run without external downloads, while 32 semantic/analyzer/batch tests (`test_semantic_matcher.py`, `test_resume_job_analyzer.py`, `test_batch_analyzer.py`) load `sentence-transformers/all-MiniLM-L6-v2` and require either a local Hugging Face cache or internet access on first run.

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

**Status: ✅ Complete**

- Resume parsing (PDF/DOCX)
- Text preprocessing
- Section extraction
- Job description parsing
- Skill normalization
- Dictionary-based skill extraction
- Skill matching
- **Consolidated skill vocabulary** (652 canonical skills across 37 categories)

### Stage 2 — Semantic Intelligence

**Status: ✅ Complete**

- Sentence Transformer integration (`all-MiniLM-L6-v2`)
- Resume embeddings generation
- Job description embeddings generation
- Cosine similarity calculation
- Semantic matcher module with validation
- Compatibility scoring (weighted: 50% required skills, 30% semantic, 20% preferred)
- Skill gap analysis (missing required/preferred skills)
- End-to-end Resume-Job analysis pipeline

### Stage 3 — Custom Skill Extraction

**Status: 🔄 Planned**

We plan to develop a custom spaCy Named Entity Recognition model.

The model will be trained on annotated resume text to identify technical skills and relevant entities.

Evaluation will include:

- Precision
- Recall
- F1-score

### Stage 4 — Feature Engineering

**Status: 🔄 Partially Complete (Core Features Done)**

Core features implemented:
- Semantic similarity ✅
- Required skill coverage ✅
- Preferred skill coverage ✅
- Skill gap identification ✅

Remaining (for Recruiter Mode ranking):
- Relevant experience extraction
- Projects relevance
- Education matching
- Certifications matching

These features will support explainable candidate evaluation and LambdaMART training.

### Stage 5 — Learning-to-Rank

**Status: 🔄 Planned**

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

**Status: 🔄 Planned**

We will build a course retrieval system using embeddings and ChromaDB.

It will recommend relevant learning resources based on missing skills.

### Stage 7 — Full Application Integration

**Status: 🔄 In Progress**

- Standalone HTML Candidate Mode UI prototype (`frontend/AlgoMind – Resume and job match.html` with client-side `localStorage`) ✅
- FastAPI backend endpoints (`backend/main.py` placeholder created; routes, schemas, and services pending)
- PostgreSQL database integration (schema design, SQLAlchemy/ORM models, Alembic migrations, persistence)
- Connect frontend to FastAPI backend (replace client-side heuristics & `localStorage`)
- Recruiter Mode UI (multi-resume upload, candidate ranking table, comparison & shortlist export)
- Streamlit interface (optional/planned)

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
7. Integrate PostgreSQL for persistent application data (users, resumes, job descriptions, analyses, saved roles, and rankings).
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

**Note:** The full-stack application is still under development. The FastAPI backend (`backend/main.py`) is not yet implemented, while the standalone HTML frontend (`frontend/AlgoMind – Resume and job match.html`) can be opened directly in a browser as a client-side prototype.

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

1. The skill extractor currently uses keyword and dictionary matching (dictionary-based, not NLP-based).
2. OCR for scanned resumes has not been implemented.
3. Semantic similarity is not equivalent to candidate qualification (cosine similarity ≠ hiring decision).
4. The custom spaCy NER model has not yet been trained (Stage 3).
5. LambdaMART has not yet been trained (Stage 5).
6. Relevance samples currently contain synthetic labels (need human-reviewed judgments).
7. Course recommendation is not yet integrated (Stage 6).
8. FastAPI backend endpoints are not yet implemented (`backend/main.py` is currently empty; planned design is in `backend/README_FASTAPI.md`).
9. The current frontend (`frontend/AlgoMind – Resume and job match.html`) is a standalone HTML/JS Candidate Mode prototype using `localStorage` and a small client-side skill dictionary; it is not yet connected to FastAPI, the Python ML Engine, or PostgreSQL, and Recruiter Mode UI is not yet built.
10. PostgreSQL database integration (models, migrations, and API persistence) is in progress.
11. Production deployment and Docker integration are pending (Stage 8).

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

The ultimate goal is to build AlgoMind - a unified Resume Intelligence Platform that helps candidates understand their job readiness while helping recruiters identify relevant candidates more efficiently.

Rather than relying exclusively on keyword matching, the platform aims to combine structured resume information, semantic understanding, skill analysis, and learning-to-rank algorithms.

The result will be a modular, explainable, and data-driven recruitment intelligence system.

---

**Project:** AlgoMind - AI-Powered Resume Intelligence & Semantic Ranking Platform  
**Development Status:** In Progress  
**Core Approach:** NLP + Machine Learning + Semantic Search + Explainable Ranking  
**Team:** Somya Goyal | Yashashvi Gupta | Shivangi Goel
=======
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
>>>>>>> e7809a8eb5c60678aab22c0cbd945716e7943129
