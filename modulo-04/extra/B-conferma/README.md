# Extra B · Uno strumento che chiede sempre conferma

Da fare dopo il blocco 04.

**Obiettivo:** aggiungere al server negozio lo strumento `crea_ordine` e marcarlo perché Claude Code chieda il permesso a ogni chiamata.

## Passi

1. Usa `soluzione/server.js` (o aggiungi tu lo strumento): nella voce di `tools/list` c'è
   ```js
   _meta: { 'anthropic/requiresUserInteraction': true }
   ```
2. Ricollega il server negozio a questo file, poi metti una regola che lo permetterebbe sempre in `.claude/settings.local.json`:
   ```json
   { "permissions": { "allow": ["mcp__negozio__crea_ordine"] } }
   ```
3. Prova, anche in modalità auto:
   ```text
   crea un ordine di 2 penne
   ```

## Cosa osservare

La richiesta di permesso compare lo stesso, senza l'opzione "non chiedere più".

## Da sapere

- Il valore deve essere il booleano `true`: altri valori sono ignorati.
- Vale anche in `acceptEdits`, `auto` e `bypassPermissions`; le regole `allow` non la saltano.
- È pensato per strumenti in cui il consenso di una persona è il punto: concedere un accesso, confermare un acquisto.
- L'ordine di questo esempio non viene salvato da nessuna parte.
