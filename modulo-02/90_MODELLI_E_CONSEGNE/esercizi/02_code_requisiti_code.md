# Laboratorio 2 · Codice → specifica → codice · OPZIONALE · 45 minuti

Si svolge solo nella variante della lezione, subito dopo il laboratorio 1 e prima della parte Claude Code. Sostituisce la pratica applicativa shipping da 45 minuti, mantenendo il totale di quattro ore. Tre catene parallele, stessi gruppi **A = 2, B = 2, C = 3**. Il docente dà una scheda privata diversa a ciascun gruppo implementer. Nessun altro la vede. Usare una copia dello starter pertinente e i soli dati sintetici della scheda.

| Passaggio | Tempo | Gruppo A | Gruppo B | Gruppo C |
|---|---:|---|---|---|
| 1 · Implementer | 17 min | Eventi | Notifiche | Abbonamenti |
| 2 · Analyst | 10 min | Specifica dal codice C | Specifica dal codice A | Specifica dal codice B |
| 3 · Reimplementer | 12 min | Replica da specifica C (notifiche) | Replica da specifica A (abbonamenti) | Replica da specifica B (eventi) |
| Confronto | 6 min | Codice A vs replica C | Codice B vs replica A | Codice C vs replica B |

**Passaggi:** A → B → C → A. L'implementer consegna **solo `01_originale_<caso>.py`**. L'analyst scrive `02_specifica_<caso>.md` senza vedere la scheda iniziale né usare una suite che riveli automaticamente tutti i casi limite. Il reimplementer riceve **solo la specifica** e scrive `03_replica_<caso>.py`, senza primo codice. Il confronto usa 2 casi ordinari e 1 discriminante per catena. Il docente rivela la scheda iniziale solo dopo aver raccolto le repliche.

## Modello analyst

- Firma, tipi e forma dell'output:
- Regole e precedenza dedotte dal codice:
- Ordine, confini temporali, arrotondamenti o deduplica osservabili:
- Comportamenti non inferibili con certezza:
- 2 esempi che permetterebbero di verificare la descrizione:

**Consegna:** `01_originale`, `02_specifica`, `03_replica`, più `04_confronto_<caso>.md` con regole conservate, perse, aggiunte e prova eseguita. Se una fase non termina, passare il file incompleto e dichiararlo; non sostituirlo silenziosamente con la soluzione del docente.
