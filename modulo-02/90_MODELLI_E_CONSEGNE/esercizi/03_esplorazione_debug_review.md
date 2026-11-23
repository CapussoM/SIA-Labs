# Scheda operativa per le demo in IDE

## Esplorazione · 10 + 6 + 4 minuti
Tre gruppi (2–2–3) ricevono rispettivamente ingresso, policy e test. Costruire una mappa senza spiegazioni orali, scambiarla e segnare ciò che la coppia ricevente non riesce a verificare. Il reviewer annota le affermazioni prive di file/funzione.

## Esplorazione
Individuare punto di ingresso, modelli, policy, selezione e test nella demo shipping. Consegnare una mappa file/funzione e il comando di verifica. Non editare.

## Pianificazione · 8 + 7 minuti
Primo gruppo: piano. Gruppo ricevente: review cieca del piano. Consegnare una domanda al PO, non una regola inventata.

## Pianificazione
Richiesta: «evita che un ordine vecchio venga rimandato indefinitamente». Proporre massimo tre passi, file previsti, test discriminante e decisione PO mancante. L'agente non deve inventare la soglia.

## Debugging · 16 + 9 minuti
Dividere l'indagine tra formula, casi limite e scope del diff. Ogni gruppo porta una prova osservata e un rischio residuo al confronto collettivo.

## Debugging
Riprodurre `python3 -m unittest discover -s tests_bug -v`. Annotare output, causa (`discount_percent` trattato come frazione anziché percentuale), fix minimo e test dopo il fix. Confrontare il diff; non cambiare la regola dello sconto oltre l'unità di misura.

## Refactoring FLEX
Refactoring di `shipping/service.py` senza cambiare comportamento. Prima: salvare output dei test e del CLI. Dopo: confrontare output, diff, casi non coperti. Nessuna promessa di equivalenza generale dai soli test.

## Review e permessi
Classificare le operazioni richieste dall'agente: Read, Edit/Write, Bash. Prima di accettarle: percorso, scopo e impatto. Alla fine, elencare file modificati, test eseguiti, esito e verifiche mancanti.
