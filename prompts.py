"""ROL 3 · Prompts y personalidad: construir el prompt de sistema."""
from pathlib import Path

CARPETA = Path(__file__).resolve().parent


def prompt_sistema():
    """Devuelve el texto que define al asistente."""
    texto = (CARPETA / "sistema.md").read_text(encoding="utf-8")
    # IDEA: añadir ejemplos de preguntas y respuestas desde ejemplos.md
    return texto
