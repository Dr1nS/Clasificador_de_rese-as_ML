"""
API REST + interfaz web — Clasificador de Reseñas
===================================================
Entrena el modelo al iniciar y sirve la UI en http://localhost:8000
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
import joblib
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field

from datasets_reseñas import DATOS_ENTRENAMIENTO

# ── Entrenamiento al arrancar ─────────────────────────────────────────────────
RUTA_MODELO = "modelo_resenas.joblib"

print("⏳ Entrenando modelo...")
df = pd.DataFrame(DATOS_ENTRENAMIENTO)
X, y = df["reseña"], df["sentimiento"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=5000, sublinear_tf=True)),
    ("clf",   LogisticRegression(max_iter=1000, C=1.0, solver="lbfgs")),
])
pipeline.fit(X_train, y_train)
acc = accuracy_score(y_test, pipeline.predict(X_test))
joblib.dump(pipeline, RUTA_MODELO)
print(f"✅ Modelo listo — Exactitud: {acc:.2%}")

# ── App FastAPI ───────────────────────────────────────────────────────────────
app = FastAPI(title="Clasificador de Reseñas", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=FileResponse)
def index():
    return FileResponse("static/index.html")


# ── Esquemas ──────────────────────────────────────────────────────────────────
class TextoEntrada(BaseModel):
    texto: str = Field(..., min_length=2, max_length=500)

class Prediccion(BaseModel):
    texto: str
    sentimiento: str
    emoji: str
    confianza: dict[str, str]


# ── Endpoint de predicción ────────────────────────────────────────────────────
EMOJIS = {"positivo": "😊 POSITIVO", "negativo": "😡 NEGATIVO"}

@app.post("/predecir", response_model=Prediccion)
def predecir(entrada: TextoEntrada):
    try:
        modelo = joblib.load(RUTA_MODELO)
        sentimiento = modelo.predict([entrada.texto])[0]
        probs = modelo.predict_proba([entrada.texto])[0]
        confianza = {k: f"{v:.1%}" for k, v in zip(modelo.classes_, probs)}
        return {
            "texto": entrada.texto,
            "sentimiento": sentimiento,
            "emoji": EMOJIS[sentimiento],
            "confianza": confianza,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
