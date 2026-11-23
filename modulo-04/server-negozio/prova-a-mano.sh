#!/bin/bash
# Parla con il server negozio a mano: initialize, notifica, tools/list, una tools/call.
# Ogni riga è un messaggio JSON-RPC. Le risposte arrivano su stdout, i log su stderr.
cd "$(dirname "$0")"

printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"prova-a-mano","version":"1.0"}}}' \
  '{"jsonrpc":"2.0","method":"notifications/initialized"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"totale_ordine","arguments":{"righe":[{"id":2,"quantita":10}],"codice_sconto":"BENVENUTO"}}}' \
| node server.js | while read -r riga; do
    if command -v jq >/dev/null; then echo "$riga" | jq -c .; else echo "$riga"; fi
  done
