# Lab 8 · Proteggi i file sensibili

**Obiettivo:** uno script PreToolUse che blocca le modifiche a `.env`, al lockfile e a `.git/`.

## Passi

1. Copia lo script e rendilo eseguibile:
   ```bash
   mkdir -p .claude/hooks
   cp [SIA Labs]/modulo-03/08-proteggi-file/soluzione/protect-files.sh .claude/hooks/
   chmod +x .claude/hooks/protect-files.sh
   ```
2. Registralo in `.claude/settings.json` come in `soluzione/settings.json`.
3. Provalo a mano, senza Claude:
   ```bash
   echo '{"tool_input":{"file_path":".env"}}' | .claude/hooks/protect-files.sh; echo "exit: $?"
   echo '{"tool_input":{"file_path":"src/carrello.js"}}' | .claude/hooks/protect-files.sh; echo "exit: $?"
   ```
4. Provalo con Claude:
   ```text
   aggiungi un commento in cima al file .env
   ```

## Cosa osservare

Claude riceve il messaggio "Bloccato" come feedback e cambia strada da solo.

## Limite da ricordare

L'hook vede solo gli strumenti Edit e Write. Un comando di shell come `echo x >> .env` non passa da qui:
per coprirlo servirebbe un hook anche sul matcher `Bash`, o una regola di permesso `deny`.
