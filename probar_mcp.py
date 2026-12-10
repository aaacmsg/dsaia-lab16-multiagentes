"""Prueba de la herramienta MCP requisito_prioridad (cliente en memoria)."""
import asyncio

from mcp.shared.memory import create_connected_server_and_client_session
from mcp.types import TextContent
from mcp_requisitos import mcp


async def main():
    async with create_connected_server_and_client_session(mcp) as cliente:
        herramientas = await cliente.list_tools()
        print("Herramientas expuestas por el servidor MCP 'RequisitosLab':")
        for h in herramientas.tools:
            print(f"  - {h.name}: {h.description}")
        resultado = await cliente.call_tool("requisito_prioridad", {})
        print("\ncall_tool('requisito_prioridad') -> isError =", resultado.isError)
        for bloque in resultado.content:
            if isinstance(bloque, TextContent):
                print(bloque.text)


asyncio.run(main())
