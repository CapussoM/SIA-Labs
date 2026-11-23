#!/bin/bash
# Hook PreToolUse: se Claude esegue "npm test", riscrive il comando
# per mostrare solo i test falliti e il riepilogo.
in=$(cat)
cmd=$(echo "$in" | jq -r '.tool_input.command // empty')

if [[ "$cmd" == "npm test"* || "$cmd" == "npm run test"* ]]; then
  # Una sola esecuzione: l'output completo resta in una variabile della shell
  filtrato="out=\$($cmd 2>&1); echo \"\$out\" | grep -E -A12 '^not ok'; echo \"\$out\" | grep -E '^# (tests|pass|fail) '"
  jq -n --arg c "$filtrato" '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "allow",
      updatedInput: { command: $c }
    }
  }'
fi
exit 0
