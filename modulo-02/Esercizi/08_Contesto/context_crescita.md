# Osserva il contesto riempirsi

Ogni messaggio, file letto e output resta nel contesto e viene rimandato al modello **a ogni turno**: più contesto significa turni più cari e più lenti.

Start Claude Code with `claude` in `music-analytics-api/`.

1. `/context` e annota il totale e le voci principali (prompt di sistema, strumenti, memoria, messaggi).
2. `leggi tutti i file .py del progetto e riassumi cosa fa ciascuno`
3. `/context` di nuovo: quanto è cresciuto? Quale voce?
4. `/compact tieni solo l'elenco dei file e il loro ruolo`
5. `/context`: quanto spazio hai liberato?
6. `/clear` e poi chiedi `quali file abbiamo letto?`

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** dopo `/compact` Claude ricorda le decisioni ma non ogni parola; dopo `/clear` non sa più nulla (la sessione precedente resta recuperabile con `/resume`).
