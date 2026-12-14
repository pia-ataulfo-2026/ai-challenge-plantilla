# GitHub AI Challenge · plantilla de equipo

Cada equipo construye **una app de chat con personalidad** (Streamlit + Claude). La plantilla ya funciona en **modo prueba** (sin clave y sin gastar): vuestro trabajo es convertirla en *vuestro* asistente, repartiendo el código por roles y uniéndolo con ramas y pull requests.

## Nuestro asistente

> Equipo: ____ · Nombre del asistente: ____ · Qué hace: ____

## Roles y ficheros

| Rol | Ficheros que le pertenecen | Qué hace |
|---|---|---|
| 1 · Interfaz | `app.py` | la página: chat, barra lateral, botones, estilo |
| 2 · Conexión LLM | `llm.py` | habla con Claude: modelo, temperatura, límites, errores |
| 3 · Prompts y personalidad | `sistema.md`, `prompts.py` | quién es el asistente, cómo responde, ejemplos |
| 4 · Historial y memoria | `historial.py` | guardar, cargar y resumir conversaciones |
| 5 · Seguridad, costes y pruebas | `costes.py`, `test_basico.py` | proteger la clave, contar tokens y gasto, pruebas automáticas |

En equipos de 4, el rol 5 se reparte: costes para el rol 2 y pruebas para el rol 4.

## Arrancar

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # y pega la clave SOLO cuando el equipo vaya a probar con Claude
streamlit run app.py
pytest                    # las pruebas no gastan: usan el modo prueba
```

## Cómo trabajamos

Lee `CONTRIBUTING.md`. En resumen: **issue → rama → commits → pull request → revisión → merge**. Nadie hace push a `main`.
