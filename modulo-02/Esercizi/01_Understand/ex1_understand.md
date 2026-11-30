# Capire codice che non hai scritto tu

Sei appena entrato in un nuovo team che lavora a una piattaforma di analisi musicale. Un collega ti ha detto che Claude Code ti aiuta a orientarti in fretta in un codice che non conosci.

Nella cartella `01_Understand/` trovi `ex1.py`, con la funzione `calculate_album_stats` (la stessa che c'è in `music-analytics-api/analytics.py`). Nome dei parametri e logica non sono ovvi a prima vista.

Avvia Claude Code con `claude` nella cartella `01_Understand/`.

1. Chiedi una spiegazione generale: `spiegami cosa fa @ex1.py in 5 righe`
2. Approfondisci i dettagli: `a cosa servono min_tracks e multiplier? Cosa succede a un album con esattamente 5 tracce?`
3. Chiedi un esempio concreto: `mostrami input e output della funzione con 3 album di esempio. Non modificare nessun file.`
4. Chiedi cosa potrebbe andare storto: `quali casi limite o problemi vedi in questa funzione?`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** Claude ha notato che il filtro usa `>` e non `>=`, e che restituisce solo i primi 5 risultati? Confronta la sua spiegazione con quello che leggi tu nel codice.

> Per installare e configurare Claude Code sul tuo computer, segui la guida di installazione.
