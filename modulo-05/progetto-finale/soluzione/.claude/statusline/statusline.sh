#!/bin/bash
# Status line: modello · percentuale di contesto · costo della sessione
in=$(cat)
m=$(echo "$in" | jq -r '.model.display_name')
p=$(echo "$in" | jq -r '.context_window.used_percentage // 0')
c=$(echo "$in" | jq -r '.cost.total_cost_usd // 0')
printf '%s · ctx %s%% · $%.2f' "$m" "$p" "$c"
