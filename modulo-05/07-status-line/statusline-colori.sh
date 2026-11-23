#!/bin/bash
# Variante: percentuale gialla sopra il 60%, rossa sopra l'80%, e cartella corrente
in=$(cat)
m=$(echo "$in" | jq -r '.model.display_name')
p=$(echo "$in" | jq -r '.context_window.used_percentage // 0' | cut -d. -f1)
c=$(echo "$in" | jq -r '.cost.total_cost_usd // 0')
d=$(basename "$(echo "$in" | jq -r '.workspace.current_dir')")

if   [ "$p" -ge 80 ]; then col='\033[31m'
elif [ "$p" -ge 60 ]; then col='\033[33m'
else                       col='\033[32m'
fi
reset='\033[0m'

printf '%s · %s · ctx %b%s%%%b · $%.2f' "$d" "$m" "$col" "$p" "$reset" "$c"
