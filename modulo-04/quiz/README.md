# Quiz · domande e risposte

## Quiz 1 · Che trasporto, e quale ambito?

| Scenario | Risposta |
| --- | --- |
| Un server che legge il database di sviluppo sul tuo portatile | stdio · local |
| Il server ufficiale di un servizio SaaS con login | http · OAuth da `/mcp` o `claude mcp login` |
| GitHub, che tutto il team deve avere nel repository | http · project, in `.mcp.json`, token in `${GITHUB_PAT}` |
| Un tuo server personale da usare in ogni progetto | user |
| Il README dice `"type": "sse"` | Funziona, ma è deprecato: cerca la versione http |

## Quiz 2 · Sicuro, da rivedere o rischioso?

| Scenario | Risposta |
| --- | --- |
| Server Postgres collegato con l'utente amministratore di produzione | Rischioso: usa un utente in sola lettura |
| Un server che scarica pagine web e le passa a Claude | Da rivedere: rischio di prompt injection, permessi stretti sugli strumenti che agiscono |
| `.mcp.json` committato con il token scritto in chiaro | Rischioso: usa `${VAR}` e una variabile d'ambiente |
| `deny` su `mcp__github__merge_pull_request` nel progetto | Sicuro: regola esplicita |
| Server di progetto caricati in una pipeline con `claude -p` | Da rivedere: vengono caricati senza approvazione; usa `--strict-mcp-config` o `disabledMcpjsonServers` |
