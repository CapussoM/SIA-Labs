# Caccia ai bug · Regole del gioco

Il progetto **BiciCittà** calcola costi, cauzioni, punti fedeltà, tessere e abbonamenti di un servizio di noleggio bici. Sopra ogni funzione sono scritte le **regole di business** (R1, R2, ...). Fanno fede le regole, non il codice.

I test del progetto sono tutti verdi. Eppure nel codice ci sono dei bug.

**Il vostro compito: trovarli, non correggerli.** Non modificate il codice.

## Come si gioca

Due round, sempre sullo stesso codice.

| Round | Durata | Strumenti |
|---|---|---|
| 1 · Senza Claude 🧠 | 20 minuti | Editor, ricerca nei file, `prova.py`, terminale. Niente Claude, niente chat, niente Copilot o suggerimenti automatici. |
| 2 · Con Claude 🤖 | 15 minuti | Claude Code, come volete, ma senza modificare i file del progetto. |

Nel round 2 contano solo i bug **nuovi**, non quelli già trovati nel round 1.

## Come si dichiara un bug

Su una riga del foglio risposte scrivete:

1. **File e funzione**, e la riga se c'è (un bug può anche essere una riga che manca);
2. la **regola violata** (per esempio *tariffe R3*);
3. un **caso che lo dimostra**: i valori in ingresso, il risultato che la regola si aspetta e quello che dà il codice;
4. facoltativo: la **correzione in pseudocodice**, come la scrivereste nel vostro linguaggio.

Un caso si prova così: aprite `prova.py`, cambiate i valori e lanciate `python3 prova.py` dalla cartella `bicicitta`.

## Punteggio

- Ogni bug vero vale da **1 a 3 punti**, secondo quanto è difficile da trovare. Il docente lo rivela alla fine.
- Ogni dichiarazione sbagliata, cioè un comportamento che rispetta le regole, vale **−1**.
- Un bug conta una volta sola, anche se lo descrivete in due righe.
- A parità di punti vince il team con più correzioni in pseudocodice giuste.

## Round 2 · Due consigli per lavorare con Claude

Avviate Claude Code con `claude` nella cartella `bicicitta`.

- Una domanda generica come «ci sono bug?» porta risposte generiche. Chiedete invece di confrontare il codice con le regole, **una regola alla volta**.
- Non fidatevi sulla parola: fatevi dare il caso e fatelo **eseguire**, poi controllate voi il risultato.

Un esempio di partenza:

```text
@noleggio/tariffe.py per ogni regola R1–R6 della docstring dimmi se il codice
la rispetta. Per ogni violazione dammi un caso: valori in ingresso, risultato
atteso secondo la regola e risultato che dà il codice. Esegui la funzione con
python3 per confermarlo. Non modificare nessun file.
```
