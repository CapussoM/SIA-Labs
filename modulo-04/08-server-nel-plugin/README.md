# Lab 8 · Il server negozio entra in kit-corso

**Obiettivo:** aggiungere il server al plugin `kit-corso` del modulo 3, portare la versione a 1.2.0, validarlo e caricarlo.

## Passi

1. Togli la versione del Lab 4, per non avere due server uguali:
   ```bash
   claude mcp remove negozio --scope user
   ```
2. Copia il server nel plugin e scrivi `.mcp.json` (vedi `soluzione/kit-corso/.mcp.json`):
   ```bash
   mkdir -p kit-corso/server
   cp modulo-04/server-negozio/server.js modulo-04/server-negozio/package.json kit-corso/server/
   ```
   `package.json` serve perché dichiara `"type": "module"`.
3. Porta `version` a `1.2.0` in `kit-corso/.claude-plugin/plugin.json`.
4. Valida e carica:
   ```bash
   claude plugin validate ./kit-corso
   claude --plugin-dir ./kit-corso
   ```
   ```text
   /mcp
   quali prodotti sono esauriti?
   ```

## Cosa osservare

- In `/mcp` il server compare come `plugin:kit-corso:negozio`.
- Le richieste di permesso usano il nome lungo `mcp__plugin_kit-corso_negozio__...`: le regole scritte per `mcp__negozio__...` non valgono più.

La soluzione contiene solo i file nuovi del plugin (manifest, `.mcp.json`, server); skill, agenti e hook restano quelli del modulo 3.
