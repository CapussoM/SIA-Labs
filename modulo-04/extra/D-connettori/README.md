# Extra D · Connettori di claude.ai e server di Claude Desktop

Da fare dopo il blocco 05.

**Obiettivo:** ritrovare in Claude Code i connettori dell'account claude.ai e importare i server già configurati in Claude Desktop.

## Passi

1. I connettori: se sei entrato in Claude Code con un account claude.ai, apri
   ```text
   /mcp
   ```
   e cerca i server che arrivano da claude.ai.
2. L'import da Claude Desktop (scegli quali server importare nella finestra che si apre):
   ```bash
   claude mcp add-from-claude-desktop
   claude mcp list
   ```
3. Domanda: se un connettore e un server locale puntano allo stesso endpoint, quale viene usato?

## Risposta al passo 3

Plugin e connettori vengono confrontati per endpoint, e un server configurato localmente ha la precedenza sul connettore.
L'ordine completo: local, project, user, plugin, connettori di claude.ai.

## Da sapere

- I connettori si aggiungono da claude.ai/customize/connectors; nei piani Team ed Enterprise li aggiungono gli amministratori.
- Chi non usa Claude Desktop salta il passo 2.
