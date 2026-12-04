from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.config import settings
from backend.database import get_db

router = APIRouter(tags=["System"])


@router.get("/health")
def health_check(request: Request, db: Session = Depends(get_db)):
    db_ok = False
    db_error = None

    try:
        db.execute(text("SELECT 1"))
        db_ok = True
    except Exception as exc:
        db_error = str(exc)

    ml_loaded = getattr(request.app.state, "resume_analyzer", None) is not None
    batch_loaded = getattr(request.app.state, "batch_analyzer", None) is not None

    payload = {
        "status": "healthy" if (db_ok and ml_loaded) else "degraded",
        "database": "connected" if db_ok else "disconnected",
        "ml_models_loaded": ml_loaded and batch_loaded,
    }
    if db_error:
        payload["database_error"] = db_error

    code = status.HTTP_200_OK if db_ok else status.HTTP_503_SERVICE_UNAVAILABLE
    return JSONResponse(content=payload, status_code=code)


@router.get("/version")
def get_version():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "embedding_model": settings.SENTENCE_TRANSFORMER_MODEL,
    }