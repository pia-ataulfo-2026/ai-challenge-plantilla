"""Pruebas que no gastan: funcionan en modo prueba."""
from costes import coste
from historial import cargar, guardar
from prompts import prompt_sistema


def test_prompt_no_vacio():
    assert len(prompt_sistema()) > 20


def test_coste_de_un_millon_de_tokens_de_entrada():
    assert abs(coste(1_000_000, 0) - 0.10) < 1e-9


def test_guardar_y_cargar(tmp_path, monkeypatch):
    import historial as h
    monkeypatch.setattr(h, "CARPETA", tmp_path)
    ruta = guardar([{"role": "user", "content": "hola"}])
    assert cargar(ruta)[0]["content"] == "hola"
