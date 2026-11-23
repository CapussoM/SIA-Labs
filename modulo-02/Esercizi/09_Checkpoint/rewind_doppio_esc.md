# Torna indietro con doppio Esc

Ogni messaggio che invii crea un checkpoint: Claude Code fotografa i file prima di modificarli. Lavora su una copia: `cp -R music-analytics-api music-lab-rewind`.

Start Claude Code with `claude` in `music-lab-rewind/`.

1. Tre messaggi, tre checkpoint:
   - `crea note.md con il titolo "Appunti del corso"`
   - `aggiungi una sezione "Git" con tre punti`
   - `riscrivi tutto il file in inglese`
2. Con il prompt **vuoto** premi **Esc Esc** (oppure `/rewind`).
3. Scegli il messaggio `riscrivi tutto il file in inglese` e ripristina **codice e conversazione**.
4. Verifica: `!cat note.md` deve essere in italiano, con titolo e sezione Git.
5. Variante: rifai la traduzione, poi ripristina **solo il codice** e chiedi `cosa ricordi dell'ultima modifica?`

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** il messaggio scelto ricompare nel prompt, pronto per essere riscritto. `/undo` è un alias di `/rewind`.
