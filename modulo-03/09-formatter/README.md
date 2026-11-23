# Lab 9 · Formattazione automatica dopo ogni modifica

**Obiettivo:** un hook PostToolUse che passa a Prettier ogni file che Claude scrive o modifica.

## Passi

1. Aggiungi la chiave `PostToolUse` in `.claude/settings.json`, **accanto** a `PreToolUse` dentro lo stesso
   oggetto `hooks`. Il risultato completo è in `soluzione/settings.json`.
2. La prima volta `npx` scarica Prettier: in aula conviene lanciare `npx prettier --version` prima del laboratorio.
3. Prova:
   ```text
   aggiungi a @src/formatta.js una costante con una stringa tra apici singoli
   ```
4. Apri il file.

## Cosa osservare

Quando funziona non vedi niente in chat: Prettier trasforma gli apici singoli in doppi e lo noti solo aprendo il file.

## Altri linguaggi

- Python: `jq -r '.tool_input.file_path' | xargs ruff format`
- Go: `jq -r '.tool_input.file_path' | xargs gofmt -w`

## Errore classico

Incollare un secondo oggetto `"hooks"` invece di aggiungere `PostToolUse` nello stesso oggetto: il JSON resta valido ma vale solo uno dei due.
