# Extra C · Claude Code come server MCP

Da fare dopo il blocco 05.

**Obiettivo:** avviare Claude Code in modalità server e collegarlo a un client MCP.

## Passi

1. Avvialo da solo per vederlo:
   ```bash
   claude mcp serve
   ```
   Il terminale resta muto e bloccato: il server stdio aspetta un client. Esci con Ctrl+C.
2. In Claude Desktop, aggiungi a `claude_desktop_config.json` il contenuto di `soluzione/claude_desktop_config.json`
   (se `claude` non è nel PATH dell'app, usa il percorso completo: `which claude`).
3. Riavvia Claude Desktop e chiedi:
   ```text
   elenca i file della cartella src
   ```

## Da sapere

Il server espone gli strumenti di Claude Code, come la lettura e la modifica di file:
è il client che si collega a dover chiedere conferma all'utente per le singole chiamate.
