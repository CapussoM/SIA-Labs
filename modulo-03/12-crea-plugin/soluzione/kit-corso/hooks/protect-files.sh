#!/bin/bash
# Blocca le modifiche ai file protetti. Registrato su PreToolUse con matcher "Edit|Write".
# L'evento arriva su stdin come JSON; jq legge direttamente lo stdin.

FILE=$(jq -r '.tool_input.file_path // empty')

for p in ".env" "package-lock.json" ".git/"; do
  if [[ "$FILE" == *"$p"* ]]; then
    echo "Bloccato: $FILE è protetto ($p)" >&2
    exit 2
  fi
done

exit 0
