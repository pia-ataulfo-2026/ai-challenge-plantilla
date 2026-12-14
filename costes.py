"""ROL 5 · Seguridad y costes: cuánto se ha gastado de los 2 $ del curso."""
# Precio por millón de tokens de claude-haiku-5-5 (comprobad la web de precios de Anthropic)
PRECIO_ENTRADA = 0.10
PRECIO_SALIDA = 0.50


def coste(tokens_entrada, tokens_salida):
    """Coste en dólares de una respuesta."""
    return tokens_entrada / 1_000_000 * PRECIO_ENTRADA + tokens_salida / 1_000_000 * PRECIO_SALIDA


def clave_parece_segura(clave):
    """Comprobación sencilla: que exista y no sea el texto de ejemplo."""
    return clave != "" and not clave.startswith("pega-aqui")
