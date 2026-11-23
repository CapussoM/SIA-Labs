#!/bin/bash
# Hook PreToolUse: blocca l'accesso al file .env e il push forzato.
# Uscita 2 = azione bloccata, il messaggio su stderr arriva a Claude.
in=$(cat)
tool=$(echo "$in" | jq -r '.tool_name')
file=$(echo "$in" | jq -r '.tool_input.file_path // empty')
cmd=$(echo "$in" | jq -r '.tool_input.command // empty')

case "$tool" in
  Read|Edit|Write)
    if [[ "$(basename "$file")" == ".env" ]]; then
      echo "Accesso a .env bloccato: contiene segreti. Usa .env.example come riferimento." >&2
      exit 2
    fi ;;
  Bash)
    if [[ "$cmd" =~ (^|[[:space:]\;\&\|])cat[[:space:]].*\.env([[:space:]]|$) ]]; then
      echo "Lettura di .env bloccata: contiene segreti." >&2
      exit 2
    fi
    if [[ "$cmd" =~ git[[:space:]]+push.*(--force|[[:space:]]-f([[:space:]]|$)) ]]; then
      echo "git push --force non è permesso in questo repository." >&2
      exit 2
    fi ;;
esac
exit 0
