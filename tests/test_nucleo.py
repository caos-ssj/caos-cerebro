"""The core: search, read and pairs, including the paths it must refuse."""
import json
import pathlib

import pytest

import nucleo

RAIZ = pathlib.Path(__file__).resolve().parents[1]
CONSULTAS = [json.loads(l) for l in (RAIZ / "evals" / "consultas.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def test_buscar_devuelve_notas_que_existen():
    notas = nucleo.buscar_notas("¿cómo vender sin presionar?", n=3)
    assert 1 <= len(notas) <= 3
    for nota in notas:
        assert (RAIZ / nota["ruta"]).is_file() and nota["resumen"]


def test_buscar_es_el_mismo_ranking_que_la_eval():
    """nucleo must rank exactly like buscar.py, so the eval measures what the MCP server and the API serve."""
    import buscar
    registros = buscar.cargar(RAIZ)
    for c in CONSULTAS[:25]:
        esperado = [r["ruta"] for r, _ in buscar.rank(c["pregunta"], registros)[:3]]
        assert [n["ruta"] for n in nucleo.buscar_notas(c["pregunta"], 3)] == esperado


def test_n_se_limita():
    assert len(nucleo.buscar_notas("ventas", n=500)) <= nucleo.N_MAX
    assert len(nucleo.buscar_notas("ventas", n=0)) <= 1


def test_leer_nota_de_un_resultado():
    ruta = nucleo.buscar_notas("MCP servidor agentes", 1)[0]["ruta"]
    nota = nucleo.leer_nota(ruta)
    assert nota["ruta"] == ruta and nota["texto"].startswith("---")
    assert nucleo.leer_nota(ruta.removesuffix(".md"))["ruta"] == ruta  # sin .md también


@pytest.mark.parametrize("ruta", ["../README.md", "/etc/passwd", "conocimiento/../LICENSE", "README.md",
                                  "conocimiento/Notas/no-existe.md", "tools/nucleo.py", ""])
def test_leer_nota_rechaza_rutas_fuera_de_conocimiento(ruta):
    with pytest.raises(nucleo.RutaNoValida):
        nucleo.leer_nota(ruta)


def test_pares_traen_su_procedencia():
    pares = nucleo.buscar_pares("vender sin presionar", n=3)
    assert pares and all({"id", "pregunta", "respuesta", "nota", "verificacion"} <= p.keys() for p in pares)
    assert all(not k.startswith("_") for p in pares for k in p)


def test_pares_filtrados_por_nota():
    nota = CONSULTAS[0]["nota"]
    pares = nucleo.buscar_pares("", nota=nota, n=10)
    assert pares and all(p["nota"] == nota for p in pares)


def test_info():
    i = nucleo.info()
    assert i["notas"] > 0 and i["pares"] > 0
