# ─── Imagen base ──────────────────────────────────────────────────────────────
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# ─── Dependencias Python ──────────────────────────────────────────────────────
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ─── Código fuente ────────────────────────────────────────────────────────────
COPY api_resenas.py .
COPY datasets_reseñas.py .
COPY static/ static/

EXPOSE 8000

CMD ["uvicorn", "api_resenas:app", "--host", "0.0.0.0", "--port", "8000"]
