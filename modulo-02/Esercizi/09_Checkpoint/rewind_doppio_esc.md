# Torna indietro con doppio Esc

Ogni messaggio che invii crea un checkpoint: Claude Code fotografa i file prima di modificarli. Lavora direttamente in `music-analytics-api/`: alla fine annullerai tutto con git.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. Tre messaggi, tre checkpoint:
   - `crea note.md con il titolo "Appunti del corso"`
   - `aggiungi una sezione "Git" con tre punti`
   - `riscrivi tutto il file in inglese`
2. Con il prompt **vuoto** premi **Esc Esc** (oppure `/rewind`).
3. Scegli il messaggio `riscrivi tutto il file in inglese` e ripristina **codice e conversazione**.
4. Verifica: `!cat note.md` deve essere in italiano, con titolo e sezione Git.
5. Variante: rifai la traduzione, poi ripristina **solo il codice** e chiedi `cosa ricordi dell'ultima modifica?`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** il messaggio scelto ricompare nel prompt, pronto per essere riscritto. `/undo` è un alias di `/rewind`.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
