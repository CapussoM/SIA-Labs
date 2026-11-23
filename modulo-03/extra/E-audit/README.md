# Extra E · Un registro di ogni comando

Da fare dopo il blocco 03 (hook).

**Obiettivo:** un hook PostToolUse su Bash che aggiunge ogni comando eseguito da Claude a un file JSONL, con data e ora.

## Passi

1. Aggiungi la chiave `PostToolUse` di `soluzione/settings.local.json` dentro l'oggetto `hooks` di `.claude/settings.local.json`.
2. Controlla che `.claude/audit.jsonl` sia in `.gitignore` (nel progetto di prova lo è già).
3. Fai lavorare Claude:
   ```text
   elenca i file più grandi del progetto e conta i TODO
   ```
4. Leggi il registro:
   ```bash
   tail -5 .claude/audit.jsonl
   jq -r '.comando' .claude/audit.jsonl
   ```

## Cosa osservare

Le modifiche fatte con Edit non compaiono: il matcher guarda solo Bash. Come le registreresti?

## Soluzione della domanda

Matcher `"Bash|Edit|Write"` e un oggetto che registra anche `.tool_input.file_path`:

```bash
jq -c '{ora: (now|todate), strumento: .tool_name, comando: .tool_input.command, file: .tool_input.file_path}'
```

Per un audit di team lo stesso evento si può inviare a un servizio condiviso con un hook di tipo `http`.
