"""The HTTP API: same answers as the core, and clean errors."""
from fastapi.testclient import TestClient

import api
import nucleo

cliente = TestClient(api.app)


def test_health():
    r = cliente.get("/health")
    assert r.status_code == 200 and r.json()["ok"] is True and r.json()["notas"] > 0


def test_search_igual_que_el_nucleo():
    r = cliente.get("/search", params={"q": "vender sin presionar", "n": 3})
    assert r.status_code == 200
    assert r.json() == nucleo.buscar_notas("vender sin presionar", 3)


def test_search_valida_parametros():
    assert cliente.get("/search", params={"q": "a"}).status_code == 422
    assert cliente.get("/search", params={"q": "ventas", "n": 99}).status_code == 422


def test_note_y_sus_errores():
    ruta = nucleo.buscar_notas("MCP servidor agentes", 1)[0]["ruta"]
    assert cliente.get("/note", params={"ruta": ruta}).json()["ruta"] == ruta
    assert cliente.get("/note", params={"ruta": "../README.md"}).status_code == 404


def test_pairs():
    r = cliente.get("/pairs", params={"q": "vender sin presionar", "n": 2})
    assert r.status_code == 200 and len(r.json()) <= 2
