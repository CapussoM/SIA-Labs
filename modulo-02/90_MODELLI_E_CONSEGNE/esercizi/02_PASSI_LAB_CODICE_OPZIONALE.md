# OPZIONALE · Laboratorio 2 passo per passo · 45 minuti

Questa variante si svolge **subito dopo il laboratorio 1 e prima della parte avanzata di Claude Code**. Sostituisce la pratica shipping da 45 minuti. [Consegna sintetica](02_code_requisiti_code.md). Gruppi A=2, B=2, C=3; tre catene in parallelo. Il docente dà la scheda iniziale **solo** al gruppo implementer: A eventi, B notifiche, C abbonamenti.

## 0–17 min · tutti Implementer

1. Aprire nella propria cartella la scheda privata e una copia del rispettivo file in [`starter_lab2/`](starter_lab2/). Non spostare la scheda privata nel workspace che consegnerete.
2. Implementare in `01_originale_<caso>.py` la funzione indicata. Se usate Claude Code già noto al gruppo: «Leggi la scheda consegnata e completa solo `01_originale_<caso>.py`. Prima di editare, elenca le regole che applicherai; dopo mostra il codice e un esempio di esecuzione». Controllare la corrispondenza con la scheda.
3. Eseguire un caso ordinario e un caso limite se possibile. Annotare quali casi sono stati realmente provati. Se non finite, consegnare codice incompleto con la nota «incompleto».
4. **Al minuto 17**, passare **solo il codice** A→B, B→C, C→A. Non passare scheda, esempi attesi, log di chat o test privati.

## 17–27 min · tutti Analyst

1. Aprire **solo** il codice ricevuto. Non chiedere la scheda e non leggere l'implementazione di riferimento. Evitare una suite che riveli automaticamente tutti i casi limite.
2. Scrivere `02_specifica_<caso>.md`: firma, input/output, regole in ordine, casi limite, confini, esempi e ciò che non è inferibile dal codice.
3. Se usate Claude Code: «Leggi solo `01_originale_<caso>.py` in sola lettura. Ricostruisci una specifica verificabile del comportamento implementato. Cita le condizioni del codice. Separa ciò che il codice dimostra da ciò che non puoi dedurre. Non cercare altri file e non modificare nulla». Controllare la risposta nel sorgente.
4. **Al minuto 27**, passare **solo la specifica scritta** A→B, B→C, C→A. Non passare il primo codice.

## 27–39 min · tutti Reimplementer

1. Aprire **solo** la specifica ricevuta in una cartella nuova, insieme allo starter vuoto della funzione. Non vedere primo codice né scheda privata.
2. Scrivere `03_replica_<caso>.py`. Se usate Claude Code: «Implementa in questo file soltanto la specifica `02_specifica_<caso>.md`. Segnala eventuali decisioni non determinate dal testo prima di scegliere. Mostra il codice e una prova che hai davvero eseguito». Il gruppo decide le assunzioni.
3. **Al minuto 39**, fermarsi e consegnare la replica, anche se incompleta.

## 39–45 min · confronto

| Caso | Implementer | Analyst | Reimplementer |
|---|---|---|---|
| Eventi | A | B | C |
| Notifiche | B | C | A |
| Abbonamenti | C | A | B |

1. Il docente rivela ora la scheda iniziale. Confrontare scheda, primo codice, specifica e replica **in quest'ordine**.
2. Provare due casi ordinari e uno che distingua le implementazioni. Annotare input, output originale, output replica e prova realmente eseguita.
3. Scrivere `04_confronto_<caso>.md`: regola conservata, regola persa, regola aggiunta dal reimplementer e prima divergenza. Se il primo codice non rispettava la scheda, registrarlo separatamente.

**Se Claude Code non è disponibile:** svolgere gli stessi passaggi manualmente. Una soluzione docente può essere usata come fallback solo se dichiarata dal docente; non presentarla come lavoro di un gruppo.
