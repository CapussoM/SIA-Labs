# Pratica applicativa Claude Code · percorso ordinario · 45 minuti

Questa attività occupa il blocco da 45 minuti **quando il laboratorio 2 opzionale non viene svolto**. Si lavora solo su una copia pulita del repository sintetico `demo/`. Il docente ha già preso la seguente decisione di business per l'esercizio:

> Gli ordini in attesa da **almeno 7 giorni** precedono gli altri. Fra gli ordini rimanenti prevalgono gli urgenti; poi l'attesa più lunga e infine l'ID alfabetico. La selezione continua a non dividere gli ordini e non supera la capacità.

| Fase | Min | Consegna |
|---|---:|---|
| Osservare | 5 | Eseguire i test e il CLI baseline, salvando risultato e file interessati. |
| Esplorare e pianificare | 10 | Individuare policy, servizio e test; dire quali file cambiano e quale prova distingue vecchia e nuova regola. |
| Implementare | 15 | Chiedere a Claude Code una patch circoscritta; controllare diff e aggiornare i test che codificano la vecchia regola. |
| Review incrociata | 10 | Scambiare diff e risultati A→B→C→A. Cercare cambi fuori scope, ordine di parità, test non eseguiti. |
| Report | 5 | Consegnare comportamento osservato, test eseguiti, esito, limiti e decisione umana iniziale. |

**Caso discriminante:** A (1 pacco, non urgente, 7 giorni), B (3 pacchi, urgente, 0 giorni), C (1 pacco, non urgente, 1 giorno), capacità 3. Con la nuova regola A parte prima di B; il gruppo deve verificare il risultato completo della selezione. Il test esistente `test_specified_example` descrive la vecchia priorità: aggiornare l'aspettativa con motivazione, non cancellare il test.

**Criteri:** patch minima, diff letto, vecchio test interpretato, nuovo caso discriminante eseguito. Se Claude Code non è disponibile, applicare la stessa procedura manualmente; dichiarare ciò che non è stato eseguito.
