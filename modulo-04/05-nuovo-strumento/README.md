# Lab 5 · Aggiungi uno strumento al server

**Obiettivo:** far aggiungere a Claude lo strumento `prodotti_esauriti` al server negozio, rileggere il codice e provarlo.

## Passi

1. In Claude Code, dalla cartella `modulo-04`:
   ```text
   in server-negozio/server.js aggiungi lo strumento prodotti_esauriti: nessun argomento, restituisce i prodotti con disponibili a 0. Description che dica quando usarlo
   ```
2. Rileggi il codice, poi prova a mano: aggiungi a `prova-a-mano.sh` una riga
   `{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"prodotti_esauriti","arguments":{}}}`.
3. Chiudi la sessione, riaprila con `claude --continue` e chiedi, senza nominare lo strumento:
   ```text
   cosa dovremmo riordinare dal fornitore?
   ```

## Cosa osservare

Al riavvio lo strumento nuovo compare in `/mcp` senza toccare la configurazione.
Se Claude non lo sceglie da solo, riscrivi la `description` e riprova.

## Soluzione

`soluzione/server.js` contiene il server con lo strumento aggiunto (cerca `prodotti_esauriti`).

## Per i più veloci

Aggiungi un argomento facoltativo `categoria` con un `enum` dei valori ammessi.
