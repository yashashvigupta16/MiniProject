FROM python:3.13-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    SEMANTIC_BACKEND=tfidf

RUN useradd -m -u 1000 user

COPY requirements-render.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements-render.txt

COPY --chown=user:user . .

USER user

EXPOSE 8080

CMD ["sh", "-c", "echo '=== Running Alembic ===' && alembic upgrade head && echo '=== Starting Uvicorn on port '${PORT:-8080}' ===' && exec uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8080} --workers 1"]
