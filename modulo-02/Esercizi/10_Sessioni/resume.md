# Chiudi e riprendi

Le sessioni sono salvate in locale e legate alla cartella in cui le avvii.

Start Claude Code with `claude` in `music-analytics-api/`.

1. `elenca tutte le funzioni del progetto che non hanno una docstring` e poi `/exit`.
2. Riprendi l'ultima sessione: `claude -c` e chiedi `qual era la prima funzione dell'elenco?`
3. `/clear` (inizia una sessione nuova) e poi `/resume`: ritrova la sessione precedente nell'elenco e riaprila.
4. `/exit`, poi da terminale `claude --resume` per vedere lo stesso elenco.
5. Prova ad avviare `claude -c` da un'altra cartella: cosa succede?

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** i checkpoint viaggiano con la sessione: anche dopo un resume puoi usare Esc Esc.
