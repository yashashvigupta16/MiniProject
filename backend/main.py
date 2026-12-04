from contextlib import asynccontextmanager
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from backend.api.routes.analyze import router as analyze_router
from backend.api.routes.auth import router as auth_router
from backend.api.routes.batch import router as batch_router
from backend.api.routes.health import router as health_router
from backend.api.routes.onet import router as onet_router
from backend.api.routes.roadmap import router as roadmap_router
from backend.api.routes.saved_roles import router as saved_roles_router
from backend.api.routes.skills import router as skills_router
from backend.config import settings
from backend.database import engine
from ml_engine.batch_analyzer import BatchResumeAnalyzer
from ml_engine.onet_reference import ONETReference
from ml_engine.resume_job_analyzer import ResumeJobAnalyzer


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: load ML models & O*NET reference once
    os.environ.setdefault("SEMANTIC_BACKEND", settings.SEMANTIC_BACKEND)
    resume_analyzer = ResumeJobAnalyzer()
    app.state.resume_analyzer = resume_analyzer
    app.state.batch_analyzer = BatchResumeAnalyzer(analyzer=resume_analyzer)
    app.state.onet_ref = ONETReference()

    yield

    # Shutdown: cleanly close DB connection pool
    engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs" if settings.ENABLE_API_DOCS else None,
    redoc_url="/redoc" if settings.ENABLE_API_DOCS else None,
)

origins = settings.cors_origins_list
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials="*" not in origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")
app.include_router(analyze_router, prefix="/api/v1")
app.include_router(batch_router, prefix="/api/v1")
app.include_router(saved_roles_router, prefix="/api/v1")
app.include_router(roadmap_router, prefix="/api/v1")
app.include_router(skills_router, prefix="/api/v1")
app.include_router(onet_router, prefix="/api/v1")

FRONTEND_HTML = Path(__file__).resolve().parent.parent / "frontend" / "AlgoMind – Resume and job match.html"


@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse(FRONTEND_HTML)