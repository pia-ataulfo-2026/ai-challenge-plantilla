"""ROL 2 · Conexión LLM: hablar con Claude, o responder en modo prueba si no hay clave."""
import os

from dotenv import load_dotenv

load_dotenv()
CLAVE = os.getenv("ANTHROPIC_API_KEY", "")
MODELO = os.getenv("MODELO", "claude-haiku-5-5")
MODO_PRUEBA = CLAVE == "" or CLAVE.startswith("pega-aqui")
MAX_TOKENS = 400


def responder(historial, sistema):
    """historial: lista de {"role", "content"}. Devuelve (texto, tokens_entrada, tokens_salida)."""
    if MODO_PRUEBA:
        ultimo = historial[-1]["content"]
        return f"(modo prueba) Has escrito: «{ultimo}»", 0, 0

    import anthropic
    cliente = anthropic.Anthropic(api_key=CLAVE)
    respuesta = cliente.messages.create(model=MODELO, max_tokens=MAX_TOKENS, system=sistema, messages=historial)
    # IDEA: capturar anthropic.APIError y devolver un mensaje amable
    return respuesta.content[0].text, respuesta.usage.input_tokens, respuesta.usage.output_tokens
