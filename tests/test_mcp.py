"""The MCP server: in-process through the SDK client, and over stdio as an agent would launch it."""
import pathlib
import sys

import anyio
from mcp import Client, StdioServerParameters

import nucleo
import servidor_mcp

RAIZ = pathlib.Path(__file__).resolve().parents[1]


async def _herramientas_y_llamada(destino):
    async with Client(destino) as cliente:
        nombres = sorted(t.name for t in (await cliente.list_tools()).tools)
        r = await cliente.call_tool("buscar_notas", {"pregunta": "vender sin presionar", "n": 2})
        return nombres, r


def _rutas(resultado):
    datos = resultado.structured_content
    filas = datos.get("result", datos) if isinstance(datos, dict) else datos
    return [f["ruta"] for f in filas]


def test_en_proceso():
    nombres, r = anyio.run(_herramientas_y_llamada, servidor_mcp.servidor)
    assert nombres == ["buscar_notas", "buscar_pares", "leer_nota"]
    assert not r.is_error
    assert _rutas(r) == [n["ruta"] for n in nucleo.buscar_notas("vender sin presionar", 2)]


def test_herramientas_de_solo_lectura():
    async def anotaciones():
        async with Client(servidor_mcp.servidor) as cliente:
            return [t.annotations for t in (await cliente.list_tools()).tools]
    assert all(a and a.read_only_hint for a in anyio.run(anotaciones))


def test_leer_nota_fuera_de_conocimiento_es_error():
    async def llamar():
        async with Client(servidor_mcp.servidor) as cliente:
            return await cliente.call_tool("leer_nota", {"ruta": "../README.md"})
    assert anyio.run(llamar).is_error


def test_por_stdio_como_un_agente():
    params = StdioServerParameters(command=sys.executable, args=[str(RAIZ / "tools" / "servidor_mcp.py")])
    nombres, r = anyio.run(_herramientas_y_llamada, params)
    assert "buscar_notas" in nombres and not r.is_error and _rutas(r)
