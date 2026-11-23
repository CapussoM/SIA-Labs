# Da vago a specifico

Lo stesso obiettivo, due prompt. Lavora su una copia: `cp -R music-analytics-api music-lab-prompt`.

Start Claude Code with `claude` in `music-lab-prompt/`.

1. Prompt vago: `migliora il codice`. Appena vedi dove sta andando premi **Esc** per fermarlo, e rifiuta le modifiche.
2. Prompt specifico: `in @analytics.py la funzione calculate_average_tracks fallisce con una lista vuota. Proponi una correzione che restituisca 0, senza cambiare il comportamento con liste non vuote. Non modificare ancora nulla.`
3. Scrivi tu un prompt specifico per questo caso: `get_artist_albums restituisce 200 anche per un artista che non esiste`.

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** un buon prompt dice dove (file), cosa non va (sintomo), i vincoli e come verificare.
