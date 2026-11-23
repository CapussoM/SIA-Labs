# Extra A · Lo stesso server, via HTTP

Da fare dopo il blocco 04.

**Obiettivo:** avviare il server Python con il trasporto Streamable HTTP e collegarlo a Claude Code come server remoto.

## Passi

In un terminale:

```bash
cd modulo-04/server-negozio-sdk
uv run --with "mcp[cli]" python server.py --http      # http://localhost:8000/mcp
```

In un altro:

```bash
claude mcp add --transport http negozio-http http://localhost:8000/mcp
claude mcp list
```

Poi spegni il server (Ctrl+C) e rilancia `claude mcp list`.

## Cosa osservare

- Nel log del server compaiono le richieste `POST /mcp`.
- Con il server spento lo stato diventa "Failed to connect".

## Discussione

In produzione: HTTPS, autenticazione (OAuth o token in un header), più client insieme.
Con stdio ogni sessione ha il suo processo; con HTTP un solo server serve tutti.

Per pulire: `claude mcp remove negozio-http`.
