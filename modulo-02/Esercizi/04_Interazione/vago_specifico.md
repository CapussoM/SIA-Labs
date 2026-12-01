# Da vago a specifico

Lo stesso obiettivo, prompt diversi. Un buon prompt dice **dove** (file), **cosa non va** (sintomo), quali **vincoli** rispettare e **come verificare**. Qui lo metti alla prova in quattro casi.

Lavora direttamente in `music-analytics-api/` e controlla di partire puliti (`git status`).

Avvia Claude Code con `claude` in `music-analytics-api/`.

## Caso A · Un bug: vago contro specifico

1. Prompt vago: `migliora il codice`. Appena vedi dove sta andando premi **Esc** e rifiuta le modifiche.
2. `/clear`, poi il prompt specifico:
   `in @analytics.py la funzione calculate_average_tracks fallisce con una lista vuota. Proponi una correzione che restituisca 0, senza cambiare il comportamento con liste non vuote. Non modificare ancora nulla.`

## Caso B · Tocca a te scrivere il prompt

3. Sintomo: `get_artist_albums restituisce 200 e una lista vuota anche per un artista che non esiste`.
   Scrivi tu un prompt specifico usando la checklist dove / cosa / vincoli / verifica. Confrontalo con quello del vicino di banco.

## Caso C · Una nuova funzione

4. Vago: `aggiungi la ricerca`. Leggi solo il piano o le domande di Claude, poi premi **Esc**.
5. `/clear`, poi specifico:
   `aggiungi a @routes.py un endpoint GET /artists/search?q=... che restituisce gli artisti il cui nome contiene q, senza distinguere maiuscole e minuscole. Se q manca restituisci 400. Aggiungi i test in tests/ e falli passare.`
6. Quante domande ti ha fatto Claude nel caso vago? E in quello specifico?

## Caso D · Un prompt con un'ipotesi sbagliata

7. `/clear`, poi: `correggi il bug in get_artist in @routes.py`
8. In `get_artist` non c'è nessun bug. Claude te lo dice, o «corregge» comunque qualcosa?

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** un prompt vago lascia a Claude le decisioni, e lui le prende. Un prompt specifico le prende per lui. Il caso D mostra il rischio opposto: un prompt sicuro di sé ma sbagliato spinge Claude a trovare un problema anche dove non c'è.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .`
