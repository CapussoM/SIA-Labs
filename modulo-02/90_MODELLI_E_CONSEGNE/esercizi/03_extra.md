# EXTRA · Tre attività autonome da 35 minuti (105 minuti in totale)

Questi blocchi sono **fuori dalla scaletta delle quattro ore**. Il docente può usarne uno, due o tre per coprire tempo disponibile. Ognuno parte da una copia pulita della demo; non richiede di aver svolto gli altri. Lavorare in gruppi A=2, B=2, C=3 e scambiare solo gli artefatti indicati. Se Claude Code non è disponibile, assumere manualmente il ruolo dell'agente e dichiarare le prove non eseguite.

## A · Handoff tecnico a una sessione nuova · 35 minuti

**Scenario:** nella demo shipping, l'ordine A è in attesa da 7 giorni e oggi non parte. Un collega deve continuare l'indagine in una sessione nuova, senza leggere la conversazione precedente. La regola aziendale anti attesa **non è definita**.

| Fase | Min | Consegna |
|---|---:|---|
| Osservazione | 5 | Eseguire o leggere `python3 -m shipping.cli`; distinguere fatto osservato e ipotesi. |
| Handoff | 10 | Ogni gruppo scrive una pagina: file/funzioni pertinenti, comando e risultato, domanda al PO, prossimo passo sicuro. |
| Ripresa incrociata | 10 | Passare il solo handoff A→B→C→A. Il gruppo ricevente indica quale file leggerebbe, quale verifica ripeterebbe e quale decisione non può prendere. |
| Confronto | 10 | Autore e ricevente confrontano omissioni; aggiungere una prova o una domanda, senza riscrivere la cronologia. |

**Artefatto:** `handoff_<gruppo>.md` e tre omissioni o conferme annotate. **Criterio:** un collega può riprendere senza inventare la policy. Ripartire sempre dalla demo originale; nessuna modifica precedente serve.

## B · Permessi e diff sotto pressione · 35 minuti

**Scenario sintetico:** l'agente propone di correggere il bug sconto, ma chiede prima di leggere l'intero workspace, poi di modificare `billing/discount.py` e `shipping/policy.py`, infine di eseguire tutti i test. Dice che il secondo edit serve «per sicurezza», senza mostrare una relazione con il bug. Il [diff candidato](extra_permessi_candidato.diff) cambia anche l'ordine di selezione degli ordini shipping. Aprirlo come file, senza applicarlo automaticamente.

| Fase | Min | Consegna |
|---|---:|---|
| Lettura del caso | 5 | Individuare il risultato richiesto: correggere solo `net_price(100, 10)`. |
| Decisione sui permessi | 10 | Per lettura, edit e comando: accesso necessario, percorso, impatto, approvazione o richiesta di restringere il comando. Valutare la richiesta: «Esegui `python3 -m unittest discover -v` dalla radice del workspace». |
| Review incrociata | 10 | Passare A→B→C→A la decisione scritta. Il gruppo ricevente cerca una modifica fuori scope e un test mancante. |
| Controllo finale | 10 | Scrivere il piano minimo, il diff atteso a parole, i comandi di verifica e ciò che resta non verificato. |

**Artefatto:** `permessi_diff_<gruppo>.md`. **Criterio:** la modifica a `shipping/policy.py` viene riconosciuta come fuori scope; il gruppo spiega come verificarlo dal diff. È una simulazione su file sintetici: nessun comando distruttivo o permesso permanente.

## C · Reverse engineering di un rate limiter · 35 minuti

**Input:** [`extra_rate_limiter.py`](../demo/labs/extra_rate_limiter.py), codice sintetico già funzionante. Leggere il codice senza ricevere una specifica. Prima di eseguire i test, scrivere una previsione per il quarto evento dello stesso utente e per un evento al secondo 60.

| Fase | Min | Consegna |
|---|---:|---|
| Previsione | 5 | Annotare comportamento atteso e incertezza su finestra temporale. |
| Esplorazione | 12 | Ogni gruppo mappa stato per utente, quota standard/premium, eventi rifiutati e `retry_after`. |
| Specifica ricostruita | 10 | Scrivere regole, input/output, confini e casi non inferibili dal codice. Scambiare A→B→C→A. |
| Test e confronto | 8 | Il ricevente propone tre test: secondo 60, quota premium, rifiuto che non consuma quota. Eseguire o simulare e confrontare con la specifica. |

**Artefatto:** `rate_limiter_<gruppo>.md` con specifica e tre test discriminanti. **Criterio:** distinguere il comportamento del codice da una policy aziendale. Non serve aver svolto il laboratorio 2.
