"""Test in memoria del server: nessun processo, nessuna porta.

Esegui con:  uv run --with "mcp[cli]" --with pytest --with anyio pytest -q
"""
import pytest
from mcp import Client

from server import mcp


@pytest.mark.anyio
async def test_totale_con_sconto() -> None:
    async with Client(mcp) as client:
        result = await client.call_tool(
            "totale_ordine", {"ids": [2], "quantita": [10], "codice_sconto": "BENVENUTO"}
        )
        assert "45.00" in result.content[0].text


@pytest.mark.anyio
async def test_cerca() -> None:
    async with Client(mcp) as client:
        result = await client.call_tool("cerca_prodotti", {"testo": "casa"})
        assert "Borraccia" in str(result.content)
