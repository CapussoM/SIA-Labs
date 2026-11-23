"""Server MCP "negozio" con l'SDK Python ufficiale (mcp 2.x).

Stesse funzioni di server-negozio/server.js, ma il protocollo lo gestisce l'SDK.
Nella 1.x la classe si chiamava FastMCP (from mcp.server.fastmcp import FastMCP).
"""
import json
import sys

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer(
    "negozio-sdk",
    instructions="Usa questi strumenti per domande su prodotti, prezzi, disponibilità e totali degli ordini del negozio.",
)

CATALOGO = [
    {"id": 1, "nome": "Penna a sfera", "prezzo": 2.0, "categoria": "cancelleria", "disponibili": 120},
    {"id": 2, "nome": "Quaderno A4", "prezzo": 5.0, "categoria": "cancelleria", "disponibili": 45},
    {"id": 3, "nome": "Zaino da città", "prezzo": 49.9, "categoria": "borse", "disponibili": 8},
    {"id": 4, "nome": "Borraccia termica", "prezzo": 19.5, "categoria": "casa", "disponibili": 0},
    {"id": 5, "nome": "Lampada da scrivania", "prezzo": 34.0, "categoria": "casa", "disponibili": 14},
]
SCONTI = {"BENVENUTO": 10, "BLACKFRIDAY": 30}


@mcp.tool()
def cerca_prodotti(testo: str) -> list[dict]:
    """Cerca nel catalogo del negozio per nome o categoria."""
    q = testo.lower()
    return [p for p in CATALOGO if q in p["nome"].lower() or q in p["categoria"]]


@mcp.tool()
def totale_ordine(ids: list[int], quantita: list[int], codice_sconto: str | None = None) -> str:
    """Calcola il totale di un ordine: ids e quantita sono liste parallele."""
    totale = 0.0
    for i, q in zip(ids, quantita):
        p = next((x for x in CATALOGO if x["id"] == i), None)
        if p is None:
            raise ToolError(f"Prodotto {i} inesistente")
        if q > p["disponibili"]:
            raise ToolError(f"Disponibili solo {p['disponibili']} pezzi di {p['nome']}")
        totale += p["prezzo"] * q
    if codice_sconto:
        if codice_sconto not in SCONTI:
            raise ToolError(f"Codice sconto {codice_sconto} non valido")
        totale -= totale * SCONTI[codice_sconto] / 100
    return f"Totale: {totale:.2f} EUR"


@mcp.resource("catalogo://prodotti")
def catalogo() -> str:
    """Catalogo completo in JSON."""
    return json.dumps(CATALOGO, ensure_ascii=False, indent=2)


@mcp.prompt()
def scheda_prodotto(id: str) -> str:
    """Scrive una scheda prodotto per il sito partendo dal catalogo."""
    p = next((x for x in CATALOGO if str(x["id"]) == id), None)
    return (
        "Scrivi una scheda prodotto di 80 parole, tono amichevole, per questo articolo:\n"
        f"{json.dumps(p, ensure_ascii=False)}"
    )


if __name__ == "__main__":
    # stdio di default; con --http usa Streamable HTTP su http://localhost:8000/mcp
    mcp.run("streamable-http" if "--http" in sys.argv else "stdio")
