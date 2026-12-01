# Un CLAUDE.md snello

CLAUDE.md è nel contesto a ogni richiesta: la documentazione consiglia di restare sotto le 200 righe. Lavora direttamente in `music-analytics-api/`: alla fine annullerai tutto con git.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `/init` per generare il CLAUDE.md.
2. `aggiungi al CLAUDE.md la documentazione completa di tutti gli endpoint, con esempi di richiesta e risposta.`
3. `/context`: quanto pesa ora la memoria?
4. `sposta la documentazione degli endpoint in una skill chiamata api-docs e lascia nel CLAUDE.md solo una riga che la cita.`
5. `/exit`, riavvia e confronta di nuovo con `/context`.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** stessa informazione, costo diverso. Riprendi `03_ClaudeMD/classify.md`: cosa sposteresti ancora fuori dal CLAUDE.md?

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
