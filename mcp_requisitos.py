"""Servidor MCP de requisitos del Lab 16 (herramienta de solo lectura).

Nota de adaptación: el enunciado del laboratorio muestra un pseudocódigo con
`from mcp.server import MCPServer` y `from mcp import Client`. El paquete
`mcp` 1.28.0 (SDK oficial instalado en este equipo) no expone esos nombres:
el servidor de alto nivel se llama `FastMCP` (`mcp.server.fastmcp.FastMCP`) y
el cliente en memoria se construye con
`mcp.shared.memory.create_connected_server_and_client_session`. Este archivo
usa la API real del SDK instalado; el comportamiento (una tool MCP real,
transporte en memoria, solo lectura) es exactamente el que pide el
enunciado.
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("RequisitosLab")


@mcp.tool()
def requisito_prioridad() -> str:
    """Devuelve el requisito autorizado para tareas."""
    return (
        "Agregar prioridad alta, media o baja; por defecto media. "
        "Rechazar otra prioridad con ValueError. "
        "Crear filtrar_por_prioridad(tareas, prioridad). "
        "Conservar agregar(tareas, titulo) y pendientes(tareas). "
        "Agregar pruebas válidas, inválidas y de regresión."
    )
