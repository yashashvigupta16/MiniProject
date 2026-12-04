# FastAPI Backend - Implementation Plan

This document outlines the planned FastAPI backend implementation for the Resume Intelligence Platform.

---

## 🎯 Overview

The FastAPI backend will serve as the API layer between the Streamlit frontend and the ML Engine. It will provide RESTful endpoints for resume analysis, candidate ranking, and future features.

**Base URL:** `http://localhost:8000/api/v1`

---

## 📋 Planned Endpoints

### Health & System
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check for load balancers |
| `GET` | `/version` | API version information |
| `GET` | `/models/info` | Loaded ML model information |

### Candidate Mode (Single Resume Analysis)
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/analyze` | Analyze a resume against a job description |
| `POST` | `/analyze/file` | Upload resume file + job description text |
| `POST` | `/skills/extract` | Extract skills from resume text only |

### Recruiter Mode (Batch Analysis)
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/batch-analyze` | Analyze multiple resumes against one job |
| `POST` | `/rank-candidates` | Rank candidates for a job description |
| `GET` | `/rankings/{job_id}` | Get cached ranking results |

### Skill Gap Analysis & Learning
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/skill-gaps` | Get detailed skill gap analysis |
| `POST` | `/courses/recommend` | Recommend courses for missing skills |
| `GET` | `/skills/catalog` | Get all known skills (with categories) |
| `GET` | `/skills/search` | Search skills by name/category |

### O*NET Reference
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/onet/software` | Search software in O*NET |
| `GET` | `/onet/occupations` | Get occupations for a software |
| `GET` | `/onet/hot-tech` | Get hot technologies |
| `GET` | `/onet/in-demand` | Get in-demand software |

---

## 📦 Request/Response Schemas

### POST `/analyze`
**Request:**
```json
{
  "resume_text": "string (cleaned resume text)",
  "job_description": "string (raw job description)",
  "options": {
    "include_sections": true,
    "include_skill_gaps": true,
    "include_semantic": true,
    "weights": {
      "required_skills": 0.50,
      "semantic_similarity": 0.30,
      "preferred_skills": 0.20
    }
  }
}
```

**Response:**
```json
{
  "resume_skills": ["Python", "Machine Learning", "SQL"],
  "job_title": "ML Engineer",
  "skill_analysis": {
    "required_skills": ["Python", "Machine Learning", "SQL"],
    "required_matched": ["Python", "SQL"],
    "required_missing": ["Machine Learning"],
    "required_coverage": 66.67,
    "preferred_skills": ["Docker", "AWS"],
    "preferred_matched": [],
    "preferred_missing": ["Docker", "AWS"],
    "preferred_coverage": 0.0,
    "additional_resume_skills": ["Pandas", "NumPy"]
  },
  "skill_gap_analysis": {
    "missing_required_skills": ["Machine Learning"],
    "missing_preferred_skills": ["Docker", "AWS"],
    "all_missing_skills": ["Machine Learning", "Docker", "AWS"],
    "total_missing_skills": 3
  },
  "semantic_analysis": {
    "cosine_similarity": 0.7234
  },
  "compatibility_analysis": {
    "compatibility_score": 71.56,
    "component_scores": {
      "required_skills": 66.67,
      "semantic_similarity": 72.34,
      "preferred_skills": 0.0
    },
    "weights": {
      "required_skills": 0.50,
      "semantic_similarity": 0.30,
      "preferred_skills": 0.20
    }
  }
}
```

### POST `/batch-analyze`
**Request:**
```json
{
  "job_description": "string",
  "resumes": [
    {"resume_id": "1", "resume_text": "..."},
    {"resume_id": "2", "resume_text": "..."}
  ],
  "options": { ... }
}
```

**Response:**
```json
{
  "job_title": "ML Engineer",
  "results": [
    {
      "resume_id": "1",
      "compatibility_score": 71.56,
      "required_coverage": 66.67,
      "semantic_similarity": 0.7234,
      "rank": 1
    },
    {
      "resume_id": "2",
      "compatibility_score": 45.21,
      "required_coverage": 33.33,
      "semantic_similarity": 0.4123,
      "rank": 2
    }
  ],
  "summary": {
    "total_candidates": 2,
    "avg_compatibility": 58.39,
    "top_candidate": "1"
  }
}
```

---

## ⚙️ Configuration

All configuration via environment variables (see `.env.example`):

| Variable | Default | Description |
|----------|---------|-------------|
| `SENTENCE_TRANSFORMER_MODEL` | `all-MiniLM-L6-v2` | Embedding model |
| `WEIGHT_REQUIRED_SKILLS` | `0.50` | Required skills weight |
| `WEIGHT_SEMANTIC_SIMILARITY` | `0.30` | Semantic similarity weight |
| `WEIGHT_PREFERRED_SKILLS` | `0.20` | Preferred skills weight |
| `MAX_FILE_SIZE_MB` | `5` | Max upload size |
| `API_HOST` | `0.0.0.0` | Server host |
| `API_PORT` | `8000` | Server port |
| `CORS_ORIGINS` | `http://localhost:8501` | Allowed origins |
| `LOG_LEVEL` | `INFO` | Log level |
| `ENABLE_API_DOCS` | `true` | Enable Swagger/ReDoc |

---

## 🏗️ Project Structure (Planned)

```
backend/
├── main.py                 # FastAPI app entry point
├── config.py               # Pydantic Settings configuration
├── logging_config.py       # Structured logging setup
├── schemas/
│   ├── __init__.py
│   ├── analyze.py          # Request/response models
│   ├── batch.py            # Batch analysis models
│   ├── skills.py           # Skill-related models
│   └── onet.py             # O*NET models
├── api/
│   ├── __init__.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── health.py
│   │   ├── analyze.py
│   │   ├── batch.py
│   │   ├── skills.py
│   │   └── onet.py
│   └── dependencies.py     # FastAPI dependencies
├── services/
│   ├── __init__.py
│   ├── analyzer_service.py # Business logic for analysis
│   ├── skill_service.py    # Skill extraction/matching
│   └── onet_service.py     # O*NET queries
├── middleware/
│   ├── __init__.py
│   ├── cors.py
│   ├── rate_limit.py
│   └── error_handling.py
└── tests/
    ├── test_api.py
    ├── test_schemas.py
    └── test_integration.py
```

---

## 🚀 Implementation Phases

### Phase 1: Foundation (Week 1)
- [ ] Create `config.py` with Pydantic Settings
- [ ] Set up structured logging
- [ ] Create Pydantic schemas in `schemas/`
- [ ] Implement `main.py` with basic FastAPI app
- [ ] Add CORS middleware
- [ ] Implement `/health` and `/version` endpoints

### Phase 2: Core Analysis API (Week 1-2)
- [ ] Implement `analyzer_service.py` wrapping `ResumeJobAnalyzer`
- [ ] Create `/analyze` endpoint with request validation
- [ ] Create `/analyze/file` endpoint for file uploads
- [ ] Add custom weights support
- [ ] Implement error handling middleware

### Phase 3: Batch & Ranking (Week 2)
- [ ] Implement `/batch-analyze` endpoint
- [ ] Implement `/rank-candidates` with sorting
- [ ] Add background task support for large batches
- [ ] Implement result caching (Redis or in-memory)

### Phase 4: Skills & O*NET APIs (Week 2-3)
- [ ] Implement skill catalog endpoints
- [ ] Implement skill search
- [ ] Implement O*NET reference endpoints
- [ ] Add course recommendation endpoint (stub)

### Phase 5: Production Hardening (Week 3)
- [ ] Add rate limiting
- [ ] Add request/response logging
- [ ] Implement authentication (API keys/JWT)
- [ ] Add OpenAPI documentation customization
- [ ] Create integration tests
- [ ] Set up CI/CD pipeline

### Phase 6: Frontend Integration (Week 3-4)
- [ ] Update Streamlit frontend to call FastAPI
- [ ] Remove direct ML Engine imports from frontend
- [ ] Add loading states and error handling
- [ ] Implement file upload via API

---

## 🔧 Development Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run development server with auto-reload
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# Run with production settings
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 4

# Run tests
pytest backend/tests/ -v

# Generate OpenAPI spec
curl http://localhost:8000/openapi.json > openapi.json
```

---

## 📝 API Documentation

Once running, interactive docs available at:
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

---

## 🔐 Security Considerations

1. **Input Validation:** All inputs validated via Pydantic models
2. **File Upload:** Size limits, type validation, sanitization
3. **Rate Limiting:** Per-IP and per-API-key limits
4. **CORS:** Restricted to configured origins
5. **Logging:** No PII in logs, structured JSON output
6. **Authentication:** API keys for production (Phase 5)

---

## 📊 Monitoring & Observability

- **Health Checks:** `/health` for k8s/load balancer probes
- **Metrics:** Prometheus metrics endpoint (future)
- **Tracing:** OpenTelemetry integration (future)
- **Logging:** Structured JSON logs with correlation IDs

---

## 🤝 Integration with Frontend

The Streamlit frontend (`frontend/app.py`) will be updated to:

1. **Remove direct ML Engine imports** - Call API instead
2. **Add API client** - Centralized HTTP client with retry logic
3. **Handle async operations** - Show progress for batch analysis
4. **Error boundaries** - User-friendly error messages
5. **Caching** - Cache API responses in session state

---

## 📚 References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [Uvicorn Deployment](https://www.uvicorn.org/deployment/)
- [Project README](../ReadMe.md) - Overall project context

---

**Status:** Planning Phase  
**Next Step:** Implement Phase 1 - Foundation