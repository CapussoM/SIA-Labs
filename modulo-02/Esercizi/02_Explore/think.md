# Analisi approfondita con il ragionamento esteso

Per le decisioni complesse, con pro e contro da pesare, usa il ragionamento esteso: scrivi **think** (o «pensa a fondo») nel prompt e Claude ragionerà più a lungo prima di rispondere.

La Music Analytics API ha bisogno di una ricerca: gli utenti vogliono trovare gli artisti per nome, ma ci sono più modi per implementarla. Fai analizzare a Claude l'approccio migliore.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. Chiedi a Claude di pensare a fondo: `think: come aggiungeresti un endpoint di ricerca che trova gli artisti per nome? Non scrivere codice.`
2. Leggi il ragionamento (compare in grigio) e l'analisi finale dei compromessi.
3. Approfondisci: `quale approccio consigli se gli artisti diventano 100.000? E se la ricerca deve ignorare maiuscole e accenti?`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** quante alternative ha considerato Claude (ricerca lineare, indice in memoria, database...)? Ha tenuto conto di come sono salvati i dati in `models.py`? Riprenderai il tema in `06_Ragionamento/modello_effort.md` e `10_Sessioni/branch_fork.md`.
