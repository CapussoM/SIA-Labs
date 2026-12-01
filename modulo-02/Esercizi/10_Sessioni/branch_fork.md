# Due strade con /branch e /fork

Esplora due soluzioni allo stesso problema senza che una contamini l'altra. Le copie lavorano sugli stessi file: resta in Plan mode.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `/plan come aggiungeresti un endpoint di ricerca degli artisti per nome?`
2. `/branch` per copiare la conversazione e spostarti nella copia.
3. `ora proponi un approccio diverso, con un indice in memoria aggiornato all'avvio`
4. `/resume` e apri la conversazione originale: il primo approccio è ancora lì, intatto.
5. Bonus: `/fork` copia la conversazione in una sessione in background mentre continui in quella corrente.
6. Da terminale: `claude -c --fork-session` riprende l'ultima sessione in una copia nuova.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** resume continua la stessa sessione; branch e fork creano una copia con un nuovo identificativo e lasciano l'originale com'era.
