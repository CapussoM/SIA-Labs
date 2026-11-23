# Lab 4 · Parla con il server a mano, poi collegalo

**Obiettivo:** mandare al server negozio messaggi JSON-RPC dal terminale, poi collegarlo a Claude Code e usarlo. Infine romperlo apposta.

## Passi

1. A mano:
   ```bash
   cd modulo-04/server-negozio
   chmod +x prova-a-mano.sh
   ./prova-a-mano.sh
   ```
   Leggi le quattro risposte: `initialize`, `tools/list`, `tools/call`. La notifica `notifications/initialized` non ha risposta perché non ha `id`.
2. Collegalo per tutti i tuoi progetti (il comando si lancia dalla cartella del server, ma il server serve nel progetto di prova):
   ```bash
   claude mcp add --scope user --transport stdio negozio -- node "$PWD/server.js"
   claude mcp list
   ```
3. Dal progetto di prova:
   ```text
   quali prodotti per la casa sono disponibili?
   quanto costano 10 quaderni con il codice BENVENUTO?
   quanto costano 3 borracce termiche?
   ```
4. Rompilo: in `server.js` cambia `console.error` in `console.log` nella riga del log, chiudi la sessione e riaprila con `claude --continue`, poi guarda `/mcp`.
5. Rimetti `console.error` e riavvia.

## Cosa osservare

- L'ultima domanda del passo 3 provoca un errore utile ("Disponibili solo 0 pezzi"): Claude lo usa per rispondere.
- Al passo 4 il server risulta in errore: su stdout deve passare solo il protocollo.
