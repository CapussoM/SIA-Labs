# Tenere il CLAUDE.md aggiornato

Il CLAUDE.md generato con `/init` è una fotografia del progetto in quel momento, e spesso gli manca qualcosa. Qui lo confronti con il codice e lo aggiorni, facendo lavorare Claude.

Lavora direttamente in `music-analytics-api/`. Serve il CLAUDE.md dell'esercizio 6: se non c'è (per esempio perché hai ripulito con git), rigeneralo con `/init`.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `quali schemi di gestione degli errori usa @routes.py? Fammi un elenco con le righe.`
2. `questi schemi sono descritti nel CLAUDE.md? Dimmi cosa c'è e cosa manca.`
3. `aggiungi al CLAUDE.md solo quello che manca, in al massimo tre righe. Mostrami la modifica prima di salvarla.`
4. `/exit`, poi apri una nuova sessione e chiedi: `aggiungi un endpoint GET /albums/<id> che restituisce un album`. Il nuovo endpoint segue lo schema degli errori che hai documentato?

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** al punto 3 Claude tende ad aggiungere più del necessario: tre righe sono un vincolo utile. Al punto 4 la regola scritta lavora per te in una sessione nuova, senza che tu la ripeta.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` (cancella anche il CLAUDE.md, se non era stato committato).
