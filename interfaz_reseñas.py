"""
Capa de interfaz gráfica para el clasificador de reseñas.
"""

import tkinter as tk
from tkinter import messagebox


def lanzar_interfaz(predecir_fn) -> None:
    """Renderiza la interfaz y usa predecir_fn para clasificar texto."""
    colors = {
        "bg_main": "#FCEFF5",     # rosa pastel muy claro
        "bg_card": "#FFFFFF",     # blanco
        "accent": "#EFA9C2",      # rosa pastel
        "accent_dark": "#D980A2", # rosa más intenso para hover
        "text": "#5A3D4D",
        "muted": "#8D6A7C",
    }

    root = tk.Tk()
    root.title("Clasificador de Reseñas")
    root.geometry("760x520")
    root.minsize(640, 440)
    root.configure(bg=colors["bg_main"])

    card = tk.Frame(root, bg=colors["bg_card"], padx=22, pady=20, bd=0)
    card.pack(fill="both", expand=True, padx=28, pady=28)

    title = tk.Label(
        card,
        text="Clasificador de Reseñas",
        font=("Segoe UI Semibold", 20),
        fg=colors["text"],
        bg=colors["bg_card"],
    )
    title.pack(anchor="w")

    subtitle = tk.Label(
        card,
        text="Escribe una reseña y descubre si el sentimiento es positivo o negativo.",
        font=("Segoe UI", 10),
        fg=colors["muted"],
        bg=colors["bg_card"],
    )
    subtitle.pack(anchor="w", pady=(4, 16))

    text_input = tk.Text(
        card,
        height=7,
        font=("Segoe UI", 11),
        wrap="word",
        bg="#FFF9FC",
        fg=colors["text"],
        relief="flat",
        padx=10,
        pady=10,
    )
    text_input.pack(fill="x")

    result_var = tk.StringVar(value="Resultado: -")
    confidence_var = tk.StringVar(value="Confianza: -")

    def analizar() -> None:
        reseña = text_input.get("1.0", "end").strip()
        if not reseña:
            messagebox.showwarning("Campo vacío", "Escribe una reseña para analizar.")
            return

        resultado = predecir_fn(reseña)
        result_var.set(f"Resultado: {resultado['emoji']}")
        confidence_var.set(f"Confianza: {resultado['confianza']}")

    btn = tk.Button(
        card,
        text="Analizar reseña",
        command=analizar,
        font=("Segoe UI Semibold", 11),
        bg=colors["accent"],
        fg="white",
        activebackground=colors["accent_dark"],
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        padx=14,
        pady=8,
    )
    btn.pack(anchor="w", pady=(14, 18))

    result_box = tk.Frame(card, bg="#FFF6FA", padx=14, pady=12)
    result_box.pack(fill="x")

    result_label = tk.Label(
        result_box,
        textvariable=result_var,
        font=("Segoe UI Semibold", 12),
        fg=colors["text"],
        bg="#FFF6FA",
    )
    result_label.pack(anchor="w")

    confidence_label = tk.Label(
        result_box,
        textvariable=confidence_var,
        font=("Consolas", 10),
        fg=colors["muted"],
        bg="#FFF6FA",
    )
    confidence_label.pack(anchor="w", pady=(5, 0))

    footer = tk.Label(
        card,
        text="Tip: prueba frases como 'Me encantó, excelente película' o 'Fue terrible y aburrida'.",
        font=("Segoe UI", 9),
        fg=colors["muted"],
        bg=colors["bg_card"],
    )
    footer.pack(anchor="w", pady=(14, 0))

    root.mainloop()
