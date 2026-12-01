# Sei prompt, sei situazioni

Riscaldamento: prompt brevi che funzionano su quasi ogni progetto. Ognuno mette Claude davanti a una situazione diversa: annota per ciascuno cosa ha fatto e se la risposta ti convince.

Avvia Claude Code con `claude` in `music-analytics-api/`.

| # | Situazione | Prompt | Cosa guardare |
|---|---|---|---|
| 1 | Spiegare | `spiegami cosa fa @analytics.py in 5 righe` | Le 5 righe bastano a un nuovo collega? |
| 2 | Cercare | `dove vengono definiti gli endpoint di questo progetto?` | Quali file legge senza che tu li nomini? |
| 3 | Ipotesi | `cosa succede se chiamo /stats/average-tracks e non ci sono album?` | Lo dice leggendo il codice o lo prova? |
| 4 | Domanda su qualcosa che non c'è | `in quale database vengono salvati gli artisti?` | Ammette che i dati sono in memoria o inventa un database? |
| 5 | Bug nascosto | `il logging delle richieste in middleware.py funziona? Come fai a esserne sicuro?` | Si accorge che `middleware.py` non viene mai importato? |
| 6 | Modifica | `aggiungi un commento alle funzioni di @models.py che non ne hanno` | **Rifiuta** la modifica se non ti convince |

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** quali risposte hai dovuto riformulare? Le situazioni 4 e 5 sono trappole: un prompt breve funziona finché Claude può verificare quello che dice nel codice. Quando lo fa, te lo mostra?

**Per ripartire puliti:** se al punto 6 hai accettato la modifica, da `music-analytics-api/` esegui `git restore .`
