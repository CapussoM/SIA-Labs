# CORE/FLEX · Claude Code in IDE, terminale e repository · passo per passo

Questa parte inizia **solo dopo il debrief del laboratorio sui requisiti e la pausa**. Il docente ha preparato una copia isolata di [`../demo/`](../demo/) per ogni gruppo. Le istruzioni da inviare a Claude qui servono a svolgere il lavoro: tecniche di Prompt e Context Engineering saranno nel modulo 03.

## Preparazione della copia · prima dell'aula

- IDE con Claude Code disponibile e accesso organizzativo già verificato dal docente; Python 3.10+ per la demo. Aprire la **copia** di `demo/`, non i file originali condivisi.
- Nel terminale integrato verificare la cartella con `pwd`. I comandi sotto vanno eseguiti dalla radice della copia, dove si trovano `shipping/`, `billing/` e `tests/`.
- Se la copia è un repository Git preparato dal docente, usare `git status --short` prima e dopo una modifica. Se non lo è, confrontare i file nell'IDE; non inizializzare Git sui materiali originali.
- Nel pannello Claude Code controllare il modo di permesso mostrato dalla versione installata. Leggere percorso e comando di ogni richiesta prima di approvarla. Se la UI differisce, il docente mostra quella effettiva.

## 1 · Collegare IDE, terminale e repository · 15 minuti CORE

1. **0–3 min:** aprire in IDE la copia di `demo/`; mostrare al compagno `shipping/cli.py`, `shipping/policy.py` e `tests/test_shipping.py` nell'albero dei file.
2. **3–6 min:** aprire il terminale integrato, eseguire `pwd` e confermare che la radice sia la copia. Eseguire `git status --short` soltanto se Git è stato preparato; annotare lo stato iniziale.
3. **6–10 min:** con un file aperto in VS Code, fare clic sull’icona Spark in alto a destra. In alternativa usare l’icona Spark nella barra laterale o la Command Palette (`Cmd+Shift+P` su Mac, `Ctrl+Shift+P` su Windows/Linux), cercando “Claude Code”. Se la CLI è già installata, dalla radice della **copia** si può usare `claude` nel terminale integrato. Controllare l’indicatore della modalità di permesso sotto il campo del messaggio e usare soltanto la modalità consentita dalla policy dell’aula. Chiedere: «Dimmi quale cartella stai osservando e quali file potresti leggere per ricostruire la selezione degli ordini. Non modificare nulla». Confrontare la risposta con la cartella aperta; una risposta non prova che tutti i file siano stati letti.
4. **10–15 min:** identificare sullo schermo dove compaiono la risposta, le eventuali richieste di accesso, il terminale e il diff. Scrivere una riga su ciò che è effettivamente visibile nella vostra versione.

**Uscita:** percorso della copia, stato iniziale e un limite dell'accesso osservato. Se Claude Code non si apre, il docente continua con codice e prompt stampati; segnare «sessione Claude non eseguita».

## 2 · Caccia ai file e mappa della codebase · 20 minuti CORE

1. **0–10 min:** A cerca il punto di ingresso, B la regola di priorità, C il test che discrimina le regole. In Claude Code chiedere: «Trova l'ingresso della demo shipping, la funzione che ordina gli ordini e quella che consuma capacità. Cita file e funzioni; non modificare file». Usare l'albero IDE per aprire davvero i riferimenti.
2. Seguire `shipping/cli.py` → `shipping/model.py` → `shipping/service.py` → `shipping/policy.py` → `tests/test_shipping.py`. Scrivere `mappa_<gruppo>.md`: ingresso, dati, funzione di ranking, selezione, test, con riferimenti ai file.
3. **10–16 min:** scambiare la sola mappa A→B→C→A. Il ricevente cerca un riferimento non verificato e un file mancante.
4. **16–20 min:** il docente mostra `python3 -m shipping.cli` e `python3 -m unittest discover -s tests -v`; confrontare l'output osservato con la mappa. Sul baseline il CLI mostra B accettato, A/C differiti; i tre test base passano. Se i risultati sono diversi, registrare l'output reale.

**Uscita:** mappa con almeno tre file/funzioni controllati e comando realmente eseguito o indicato come non eseguito.

## 3 · Pianificare senza modificare · 15 minuti CORE

1. **0–8 min:** leggere la richiesta incompleta «evita che un ordine vecchio resti indefinitamente in attesa». In Claude Code chiedere: «Prepara un piano di massimo tre passi. Elenca decisioni di business mancanti, file che toccheresti, test discriminanti e rischi. Non modificare file». Scrivere `piano_<gruppo>.md`.
2. Identificare la domanda al PO: quale soglia di attesa e quale precedenza rispetto all'urgenza? **Non lasciare che l'agente scelga la risposta come fatto aziendale.**
3. **8–15 min:** passare il piano A→B→C→A. Il gruppo ricevente controlla scope, test e decisione PO aperta. Restituire una review di tre righe.

**Uscita:** piano e review. Non eseguire ancora la modifica anti attesa.

## 4 · Pratica applicativa shipping · 45 minuti CORE nel percorso ordinario

**Saltare l'intera sezione se è stato scelto il laboratorio 2 opzionale.** Usare la [consegna applicativa](05_pratica_claude_shipping.md): il PO sintetico ha deciso «attesa ≥7 giorni prima degli altri, poi urgenza, attesa e ID». La decisione è già data, quindi il compito qui è governare Claude Code e verificare la patch.

1. **0–5 min:** in una copia pulita, eseguire `python3 -m shipping.cli` e `python3 -m unittest discover -s tests -v`. Salvare l'output baseline. Se Git c'è, `git status --short` deve essere controllato prima di iniziare.
2. **5–15 min:** chiedere a Claude Code: «Con la regola PO indicata nella consegna, individua i file che cambieresti e un test che distingue la regola nuova da quella attuale. Mostra il piano, senza editare». Aprire manualmente `shipping/policy.py`, `shipping/service.py` e il test. Il gruppo approva un piano circoscritto.
3. **15–30 min:** dare l'istruzione di implementazione: «Applica solo la regola PO in `shipping/policy.py` e aggiorna i test che esprimono la vecchia priorità. Non cambiare il servizio greedy o il billing. Mostra il diff prima di dichiarare il lavoro finito». Leggere ogni permesso. Se Claude propone altri file, fermarsi e chiedere perché.
4. Eseguire i test e il CLI **nella copia modificata**. Il vecchio `test_specified_example` cambia aspettativa con la nuova regola: correggerlo con motivazione e aggiungere il caso A/B/C. Verificare che il CLI mostri A e C accettati e B differito.
5. **30–40 min:** scambiare diff e log dei test A→B→C→A. Il reviewer cerca file fuori scope, test cancellati, risultato non provato, parità non coperta. Usare `git diff` se disponibile, altrimenti il confronto dell'IDE.
6. **40–45 min:** consegnare `report_shipping_<gruppo>.md`: decisione PO data, file cambiati, comandi realmente eseguiti, risultati, diff esaminato, rischio residuo.

**Uscita:** patch in copia, test e report. Se Claude non risponde, applicare manualmente lo stesso piano e dichiarare «implementazione manuale».

## 5 · Debugging del bug billing · 20 minuti CORE

1. **0–4 min:** aprire una copia pulita o ripristinata della demo. Eseguire `python3 -m unittest discover -s tests_bug -v`. **Il fallimento è intenzionale:** atteso `90.00`, osservato `-900.00`. Salvare il messaggio reale.
2. **4–8 min:** chiedere a Claude Code: «Indaga il fallimento in `tests_bug` senza modificare file. Distingui sintomo, causa e unità di misura della percentuale; cita funzione e test. Proponi fix minimo e come verificarlo». Controllare il codice in `billing/discount.py`.
3. **8–14 min:** autorizzare soltanto la correzione circoscritta in `billing/discount.py`. Eseguire `python3 -m unittest discover -s tests_bug -v`, poi `python3 -m unittest discover -s tests -v` per regressione shipping. Leggere il diff.
4. **14–20 min:** A presenta causa, B casi limite 0%/100%, C scope del diff. Scrivere atteso, osservato e un test non coperto. Non confondere test del bug e suite totale: uno fallisce nella baseline per progetto.

**Uscita:** causa verificata, fix minimo e risultati dei comandi realmente eseguiti. Se Python manca, discutere il codice e scrivere «verifica live non eseguita».

## 6 · Permessi, modifiche e review · 15 minuti CORE

1. **0–3 min:** aprire la [scheda permessi](04_permessi_review.md). Classificare lettura di `shipping/policy.py`, edit di `billing/discount.py` e comando di test come Read, Edit/Write o Bash.
2. **3–9 min:** nei gruppi A e B una persona propone e l'altra approva; in C la terza fa reviewer. Per ogni richiesta leggere percorso, comando, cartella di esecuzione e impatto prima di scegliere. Se non appare una richiesta reale, usare le tre carte della scheda senza inventare una schermata.
3. **9–15 min:** review incrociata A→B→C→A del diff o della decisione scritta. Segnare file fuori scope, comando non eseguito e permesso troppo ampio. Non creare regole permanenti per comodità.

**Uscita:** tre decisioni motivate e una review del diff. Le opzioni UI dipendono da versione e policy dell'organizzazione.

## 7 · Refactoring e confronto · 35 minuti FLEX

1. **0–5 min:** partire da una copia pulita di `shipping/service.py`; salvare output di `python3 -m shipping.cli` e `python3 -m unittest discover -s tests -v`.
2. **5–20 min:** chiedere a Claude Code: «Semplifica solo `shipping/service.py` mantenendo l'ordine, le eccezioni e la selezione greedy. Prima indica i test disponibili e i casi non coperti; dopo mostra il diff». Approvare solo il file previsto, poi ripetere CLI e test.
3. **20–30 min:** confrontare in gruppo dove appaiono file, diff, risultati dei test e permessi in IDE e terminale. Scrivere un vantaggio pratico e un punto da controllare manualmente.
4. **30–35 min:** scambiare una review breve; nessuno conclude «equivalenza generale» dai soli tre test.

**Uscita:** diff, output prima/dopo e limite della verifica. Questo blocco FLEX può essere ridotto se il tempo slitta.

## 8 · Chiusura · 5 minuti CORE

Ogni gruppo completa il runbook della [scheda partecipanti](../scheda_partecipanti.md): Explore → Plan → Implement → Verify. Mostra una prova reale e una verifica aperta. Il docente riprende una divergenza del laboratorio iniziale: quale decisione umana avrebbe evitato il problema?

## Fonti operative

[Claude Code in VS Code](https://code.claude.com/docs/en/vs-code), [workflow comuni](https://code.claude.com/docs/en/common-workflows), [permessi](https://code.claude.com/docs/en/permissions), consultate il 20 novembre 2026. UI, login e policy concrete vanno controllati nell'ambiente dell'aula.
