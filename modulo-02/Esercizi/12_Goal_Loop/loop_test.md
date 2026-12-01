# /loop: un prompt che si ripete

`/loop` rilancia un prompt a intervalli mentre la sessione resta aperta: utile per sorvegliare test, build o CI. Lavora direttamente in `music-analytics-api/`.

Avvia Claude Code con `claude` in `music-analytics-api/` e tieni la stessa cartella aperta anche in VS Code.

1. Avvia la sorveglianza a intervallo fisso:
   `/loop 1m esegui python3 -m unittest discover -s tests e dimmi in una riga quanti test falliscono`
2. In VS Code rompi `analytics.py` (per esempio cambia `/ len(albums)` in `/ 2`) e salva. Aspetta il giro successivo.
3. Ripara il file e aspetta un altro giro.
4. `quali task programmati ho?` e poi `cancella il loop dei test`. Prova prima con **Esc**: un loop a intervallo fisso non si ferma così.
5. Loop a ritmo libero: `/loop controlla se i test in tests sono verdi e fermati quando lo sono`. Claude sceglie l'attesa (da 1 minuto a 1 ora) e la stampa a ogni giro. Questo si ferma con **Esc** mentre aspetta.
6. Promemoria singolo: `tra 2 minuti ricordami di fare commit`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** i giri partono solo tra un turno e l'altro e solo finché la sessione è aperta. Ogni giro è una richiesta al modello, anche mentre non scrivi: non lasciare loop dimenticati.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
