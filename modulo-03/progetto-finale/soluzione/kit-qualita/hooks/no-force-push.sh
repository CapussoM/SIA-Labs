#!/bin/bash
# Blocca git push --force. Registrato su PreToolUse con matcher "Bash".

CMD=$(jq -r '.tool_input.command // empty')

if echo "$CMD" | grep -q 'git push.*--force'; then
  echo "Bloccato: niente force push. Usa un nuovo commit o chiedi al team." >&2
  exit 2
fi

exit 0
