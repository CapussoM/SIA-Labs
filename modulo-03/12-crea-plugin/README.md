# Lab 12 · Trasforma i laboratori in un plugin

**Obiettivo:** spostare skill, subagent e hook creati finora in un plugin `kit-corso`, validarlo e caricarlo senza installarlo.

## Passi

1. Struttura:
   ```bash
   mkdir -p kit-corso/.claude-plugin kit-corso/hooks
   ```
2. Manifest: copia `soluzione/kit-corso/.claude-plugin/plugin.json` e metti il tuo nome in `author`.
3. Componenti:
   ```bash
   cp -r .claude/skills .claude/agents kit-corso/
   cp .claude/hooks/protect-files.sh kit-corso/hooks/
   ```
4. Hook del plugin: copia `soluzione/kit-corso/hooks/hooks.json` (usa `${CLAUDE_PLUGIN_ROOT}`, non `$CLAUDE_PROJECT_DIR`).
5. Valida:
   ```bash
   claude plugin validate ./kit-corso
   ```
6. Caricalo solo per questa sessione:
   ```bash
   claude --plugin-dir ./kit-corso
   ```
   ```text
   /kit-corso:messaggio-commit fix
   ```
7. Dopo una modifica ai file del plugin: `/reload-plugins`.

## Cosa osservare

`/messaggio-commit` e `/kit-corso:messaggio-commit` convivono finché non togli gli originali da `.claude/`.

## Attenzione

Gli hook non hanno prefisso: finché restano anche in `.claude/settings.json` scattano due volte.
Verificato il plugin, togli gli originali da `.claude/` e l'oggetto `hooks` dalle impostazioni.
Se qualcosa non si carica, la scheda **Errors** di `/plugin` dice perché.
