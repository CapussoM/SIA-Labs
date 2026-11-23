# Laboratori · Modulo 4 · MCP e connettori

Materiali per i laboratori del modulo. Ogni cartella numerata ha un `README.md` con consegna, passi e cosa osservare; dove serve, una cartella `soluzione/`.

## Prerequisiti

- Claude Code aggiornato
- Node.js 18 o successivo e `npx` (server negozio, Lab 1, MCP Inspector)
- `uv` per l'SDK Python (Lab 7, Extra A): https://docs.astral.sh/uv/
- jq (facoltativo, per leggere meglio le risposte di `prova-a-mano.sh`)
- Per il Lab 2: un token GitHub personale *fine-grained* in sola lettura
- Il progetto di prova e il plugin `kit-corso` del modulo 3

## I due server di riferimento

| Cartella | Cosa contiene | Verificato con |
| --- | --- | --- |
| `server-negozio/` | Server MCP stdio scritto da zero in Node, senza dipendenze: 2 strumenti, 2 risorse, 1 prompt | Claude Code (`claude mcp list`: Connected) |
| `server-negozio-sdk/` | Lo stesso server con l'SDK Python ufficiale (`mcp` 2.x, classe `MCPServer`), più test in memoria e switch `--http` | `mcp` 2.3.0, stdio e HTTP |

## Indice

| Cartella | Laboratorio | Blocco |
| --- | --- | --- |
| `01-server-locale` | Un server locale con un confine preciso | 02 Usare |
| `02-github-team` | GitHub per tutto il team, senza token nel repository | 02 Usare |
| `03-permessi-contesto` | Permessi e contesto sul server docs | 03 Sicurezza |
| `04-parla-col-server` | Parla con il server a mano, poi collegalo | 04 Costruire |
| `05-nuovo-strumento` | Aggiungi uno strumento al server | 04 Costruire |
| `06-risorse-prompt` | Risorse e prompt del server negozio | 04 Costruire |
| `07-sdk-python` | SDK, Inspector e test in memoria | 04 Costruire |
| `08-server-nel-plugin` | Il server negozio entra in kit-corso | 05 Distribuire |
| `progetto-finale` | Il server MCP "segnalazioni" del team | 06 |
| `quiz` | Domande e risposte dei due quiz | — |
| `extra/A`–`extra/D` | Laboratori extra se avanza tempo | dopo i blocchi 04 e 05 |

## Note per il docente

- Conviene copiare questa cartella accanto al progetto di prova, per esempio in `~/modulo-04`.
- Se in aula `npx` o la rete sono limitati, il Lab 1 si può saltare: dal Lab 4 in poi tutto funziona offline con `server-negozio`.
- L'SDK Python è passato dalla 1.x (`FastMCP`) alla 2.x (`MCPServer`) con cambi di nomi: controlla la versione prima del corso.
- Contenuti verificati a novembre 2026 su code.claude.com/docs/en/mcp.
