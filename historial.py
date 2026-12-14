"""ROL 4 · Historial y memoria: guardar y cargar conversaciones en historial/*.json."""
import json
from datetime import datetime
from pathlib import Path

CARPETA = Path(__file__).resolve().parent / "historial"


def guardar(historial):
    """Guarda la conversación en un fichero con la fecha y la hora. Devuelve la ruta."""
    CARPETA.mkdir(exist_ok=True)
    ruta = CARPETA / f"conversacion_{datetime.now():%Y%m%d_%H%M%S}.json"
    ruta.write_text(json.dumps(historial, ensure_ascii=False, indent=2), encoding="utf-8")
    return ruta


def cargar(ruta):
    return json.loads(Path(ruta).read_text(encoding="utf-8"))


def listar():
    """Rutas de las conversaciones guardadas, de la más nueva a la más antigua."""
    return sorted(CARPETA.glob("conversacion_*.json"), reverse=True)
    # IDEA: recortar el historial si es muy largo para no gastar tokens
