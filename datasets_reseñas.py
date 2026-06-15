"""
Datasets para el clasificador de reseñas.
"""

DATOS_ENTRENAMIENTO = {
    "reseña": [
        # Positivas
        "La película fue increíble, me encantó cada escena",
        "Excelente actuación, los actores estuvieron brillantes",
        "Una obra maestra del cine moderno, muy recomendada",
        "Me dejó sin palabras, absolutamente emocionante",
        "Historia fascinante con un final sorprendente",
        "Muy buena película, la disfruté muchísimo",
        "Los efectos visuales son espectaculares",
        "Una experiencia cinematográfica única e inolvidable",
        "El guion es brillante y los personajes muy bien desarrollados",
        "Sin duda la mejor película del año, impresionante",
        "Me encantó, la recomiendo ampliamente",
        "Perfecta en todos los aspectos, una joya del cine",

        # Negativas
        "Muy aburrida, me quedé dormido a la mitad",
        "Una pérdida total de tiempo, terrible argumento",
        "Los actores actuaron muy mal, historia sin sentido",
        "Decepcionante, esperaba mucho más de esta película",
        "Pésimo guion, no tiene coherencia ninguna",
        "Horrible, la peor película que he visto en años",
        "Muy mala, los efectos especiales son un desastre",
        "Totalmente aburrida y predecible desde el inicio",
        "No vale la pena, muy mala producción",
        "Una basura de película, no la recomiendo para nada",
        "Me aburrí muchísimo, historia sin sentido y mal actuada",
        "Terrible, perdí dos horas de mi vida viéndola",
    ],
    "sentimiento": (
        ["positivo"] * 12 +
        ["negativo"] * 12
    ),
}

NUEVAS_RESEÑAS = [
    "La película fue increíble",
    "Muy aburrida",
    "No me gustó para nada, muy mala",
    "Excelente, la recomiendo totalmente",
    "Regular, ni buena ni mala",
]
