# Lab 7 · SDK, Inspector e test in memoria

**Obiettivo:** aprire il server Python nell'MCP Inspector, eseguire i suoi test senza processi né porte, collegarlo a Claude Code accanto a quello in Node.

Il codice è in `../server-negozio-sdk/`.

## Passi

```bash
cd modulo-04/server-negozio-sdk

# 1 · l'Inspector nel browser (richiede Node.js)
uv run --with "mcp[cli]" mcp dev server.py

# 2 · i test, con il client in memoria
uv run --with "mcp[cli]" --with pytest --with anyio pytest -q

# 3 · collegalo a Claude Code
claude mcp add --scope user --transport stdio negozio-sdk -- uv run --with "mcp[cli]" python "$PWD/server.py"
claude mcp list
```

## Cosa osservare

- Nell'Inspector l'`inputSchema` di `totale_ordine` è generato dai tipi Python.
- Prova `totale_ordine` con l'id 4 (esaurito): grazie a `ToolError` il messaggio arriva a Claude.
  Cambia `ToolError` in `ValueError` e riprova: arriva solo "Error executing tool".

## Domanda

Con due server che fanno la stessa cosa, quale userà Claude? Dipende da description e istruzioni: provalo.

## Nota sulle versioni

Il codice usa `mcp` 2.x (`from mcp.server import MCPServer`). Gli esempi online con
`from mcp.server.fastmcp import FastMCP` sono per la 1.x.
