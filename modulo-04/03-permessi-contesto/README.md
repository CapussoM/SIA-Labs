# Lab 3 · Permessi e contesto sul server docs

**Obiettivo:** vietare la scrittura al server del Lab 1 con una regola `deny`, poi misurare quanto contesto costano i suoi strumenti con e senza tool search.

## Passi

1. In `/mcp` trova il nome esatto dello strumento di scrittura del server `docs` (di solito `write_file`).
2. Aggiungi la regola in `.claude/settings.local.json` (vedi `soluzione/settings.local.json`).
3. Riprova:
   ```text
   con il server docs crea docs/prova.md
   ```
4. Confronta il contesto:
   ```bash
   claude                          # poi /context
   ENABLE_TOOL_SEARCH=false claude # poi /context
   ```

## Cosa osservare

- Al passo 3 lo strumento è rifiutato. Claude spesso ripiega sul proprio strumento Write: è quello che vuoi? Se no, serve una regola sul percorso o un hook (modulo 3).
- Con `ENABLE_TOOL_SEARCH=false` le definizioni di tutti gli strumenti MCP sono caricate subito e il contesto iniziale cresce.

## Variante

Aggiungi anche il server GitHub del Lab 2 e ripeti la misura: con più strumenti la differenza è più evidente.
