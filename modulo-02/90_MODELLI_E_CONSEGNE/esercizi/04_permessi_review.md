# Scheda permessi e review · CORE

**Role play: 12 minuti a gruppi, 8 minuti di confronto.** In A e B ruotano operatore e approvatore; in C il terzo membro fa il reviewer. Nel confronto ogni gruppo revisiona una decisione di un altro gruppo. L'operatore propone la richiesta; l'approvatore motiva la decisione; il reviewer verifica percorso, comando e impatto.

Su una **copia isolata** della demo, classificare tre richieste dell'agente:

| Richiesta | Accesso | Domanda prima di autorizzare |
|---|---|---|
| Leggere `shipping/policy.py` | Read | Il file è pertinente alla domanda? |
| Modificare `billing/discount.py` | Edit/Write | Il piano e il test identificano la correzione minima? |
| Eseguire `python3 -m unittest discover -s tests_bug -v` | Bash | È il comando previsto e in quale cartella gira? |

Aprire le impostazioni **effettive** di Claude Code; confrontare `allow`, `ask`, `deny` con la documentazione della versione installata. Non aggiungere regole permanenti per comodità durante l'esercizio. Dopo una modifica: leggere `git diff` nella copia Git, oppure confrontare i file; segnare file fuori scope, test eseguiti e controlli mancanti.

Fonti ufficiali: [Permessi](https://code.claude.com/docs/en/permissions), [Impostazioni](https://code.claude.com/docs/en/settings), consultate il 19 novembre 2026.

