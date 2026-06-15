"""
Clasificador de Reseñas (Positivo / Negativo)
==============================================
Herramientas: pandas · scikit-learn · joblib

Flujo:
  1. Dataset de entrenamiento (reseñas en español)
  2. Vectorización con TF-IDF
  3. Entrenamiento con Regresión Logística
  4. Guardado del modelo con joblib
  5. Predicción sobre nuevas reseñas
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
from sklearn.pipeline import Pipeline
import joblib
from datasets_reseñas import DATOS_ENTRENAMIENTO, NUEVAS_RESEÑAS
from interfaz_reseñas import lanzar_interfaz

# ─────────────────────────────────────────────
# 1. DATASET DE ENTRENAMIENTO
# ─────────────────────────────────────────────
df = pd.DataFrame(DATOS_ENTRENAMIENTO)
print("─" * 50)
print("📊 Dataset de entrenamiento")
print(f"   Total reseñas : {len(df)}")
print(f"   Positivas     : {(df['sentimiento'] == 'positivo').sum()}")
print(f"   Negativas     : {(df['sentimiento'] == 'negativo').sum()}")
print("─" * 50)

# ─────────────────────────────────────────────
# 2. PREPARACIÓN DE DATOS
# ─────────────────────────────────────────────
X = df["reseña"]
y = df["sentimiento"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ─────────────────────────────────────────────
# 3. PIPELINE: TF-IDF + REGRESIÓN LOGÍSTICA
# ─────────────────────────────────────────────
pipeline = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            ngram_range=(1, 2),   # unigramas y bigramas
            max_features=5000,    # vocabulario máximo
            sublinear_tf=True,    # escala logarítmica para TF
        ),
    ),
    (
        "clf",
        LogisticRegression(
            max_iter=1000,
            C=1.0,                # regularización
            solver="lbfgs",
        ),
    ),
])

# ─────────────────────────────────────────────
# 4. ENTRENAMIENTO
# ─────────────────────────────────────────────
pipeline.fit(X_train, y_train)
print("✅ Modelo entrenado correctamente\n")

# ─────────────────────────────────────────────
# 5. EVALUACIÓN
# ─────────────────────────────────────────────
y_pred = pipeline.predict(X_test)

print("📈 Métricas de evaluación")
print(f"   Exactitud (accuracy): {accuracy_score(y_test, y_pred):.2%}\n")
print(classification_report(y_test, y_pred))

# ─────────────────────────────────────────────
# 6. GUARDAR MODELO CON JOBLIB
# ─────────────────────────────────────────────
RUTA_MODELO = "modelo_reseñas.joblib"
joblib.dump(pipeline, RUTA_MODELO)
print(f"💾 Modelo guardado en: {RUTA_MODELO}\n")

# ─────────────────────────────────────────────
# 7. FUNCIÓN DE PREDICCIÓN
# ─────────────────────────────────────────────
EMOJIS = {"positivo": "😊 POSITIVO", "negativo": "😡 NEGATIVO"}

def predecir(reseña: str, modelo_path: str = RUTA_MODELO) -> dict:
    """
    Carga el modelo guardado y predice el sentimiento de una reseña.

    Parámetros
    ----------
    reseña : str
        Texto de la reseña a clasificar.
    modelo_path : str
        Ruta al archivo .joblib del modelo.

    Retorna
    -------
    dict con 'sentimiento', 'emoji' y 'confianza'
    """
    modelo = joblib.load(modelo_path)
    sentimiento = modelo.predict([reseña])[0]
    probabilidades = modelo.predict_proba([reseña])[0]
    clases = modelo.classes_
    confianza = dict(zip(clases, probabilidades))

    return {
        "sentimiento": sentimiento,
        "emoji"      : EMOJIS[sentimiento],
        "confianza"  : {k: f"{v:.1%}" for k, v in confianza.items()},
    }


print("─" * 50)
print("🎬 Predicciones sobre nuevas reseñas")
print("─" * 50)

for reseña in NUEVAS_RESEÑAS:
    resultado = predecir(reseña)
    print(f'Reseña    : "{reseña}"')
    print(f"Resultado : {resultado['emoji']}")
    print(f"Confianza : {resultado['confianza']}")
    print()


if __name__ == "__main__":
    lanzar_interfaz(predecir)
