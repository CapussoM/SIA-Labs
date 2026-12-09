# Caccia ai bug a punti · Regole del gioco

Il progetto **BiciCittà** calcola costi, cauzioni, punti fedeltà, tessere, abbonamenti, prezzi per i gruppi, fasce orarie e valutazioni di un servizio di noleggio bici. Sopra ogni funzione sono scritte le **regole di business** (R1, R2, ...). Fanno fede le regole, non il codice.

I test del progetto sono tutti verdi. Eppure nel codice ci sono dei bug.

**Non modificate il codice del progetto.** Il gioco ha due fasi, ognuna con un round senza Claude e uno con Claude.

| Fase | Round | Durata | Cosa fate | Strumenti |
|---|---|---|---|---|
| 1 · Caccia ai bug | 1 🧠 | 20 minuti | Trovate i bug leggendo regole e codice | Senza Claude |
| | 2 🤖 | 15 minuti | Trovate i bug che vi mancano | Con Claude |
| 2 · I casi limite | 3 🧠 | 15 minuti | Scrivete test per i casi limite | Senza Claude |
| | 4 🤖 | 15 minuti | Aggiungete i test che vi mancano | Con Claude |

**Senza Claude** vuol dire: editor, ricerca nei file, terminale, `prova.py`, `prova_casi.py`, carta e penna. Niente Claude, niente chat, niente Copilot o suggerimenti automatici.

## Fase 1 · Caccia ai bug

File: `tariffe.py`, `cauzioni.py`, `fedelta.py`, `tessere.py`, `abbonamenti.py`.

Per ogni bug, una riga del foglio risposte con:

1. **file e funzione**, e la riga se c'è (un bug può anche essere una riga che manca);
2. la **regola violata** (per esempio *tariffe R3*);
3. un **caso che lo dimostra**: valori in ingresso, risultato che la regola si aspetta, risultato che dà il codice;
4. facoltativo: la **correzione in pseudocodice**.

Un caso si prova così: aprite `prova.py`, cambiate i valori e lanciate `python3 prova.py` dalla cartella `bicicitta`.

**Punti:** ogni bug vero vale da 1 a 3 punti, secondo quanto è difficile da trovare. Ogni dichiarazione sbagliata vale −1. Nel round 2 contano solo i bug nuovi. A parità vince chi ha più correzioni in pseudocodice giuste.

## Fase 2 · I casi limite

File: `comitive.py`, `orari.py`, `valutazioni.py`. In queste funzioni i casi normali funzionano: i bug stanno **sui confini**. Qui non si cercano i bug leggendo il codice: si scrivono **test** che li facciano emergere.

Un test è una riga in `casi_limite.py`:

```python
("prezzo_comitiva", (2, 1000), 2000),
("fascia_oraria", ("08:30",), "giorno"),
("prezzo_comitiva", (0, 1000), "ERRORE"),
```

Cioè: nome della funzione, valori in ingresso tra parentesi (con una virgola se è uno solo), risultato atteso. Se la regola dice che è un errore, il risultato atteso è `"ERRORE"`. **Il risultato atteso si decide leggendo le regole, non il codice.**

Lanciate i vostri test con `python3 prova_casi.py`:

- **OK**: il codice fa quello che vi aspettate;
- **FALLITO**: o avete trovato un bug, o avete sbagliato il risultato atteso. Ricontrollate la regola.

Dove cercare i casi limite: i **confini** di ogni intervallo (il primo e l'ultimo valore ammessi, e quelli subito fuori), i **valori speciali** (zero, vuoto, tutto fuori intervallo) e gli **arrotondamenti**.

**Fine del round 3:** salvate una copia del file, che servirà per il punteggio:

```sh
cp casi_limite.py casi_limite_round3.py
```

**Punti:** il docente esegue i vostri test su versioni del codice che contengono un bug alla volta. Ogni bug che almeno un vostro test fa emergere vale da 1 a 3 punti. Ogni test con un risultato atteso sbagliato vale −1. Nel round 4 contano solo i bug nuovi.

## Round con Claude · Consigli

Avviate Claude Code con `claude` nella cartella `bicicitta`.

- Una domanda generica porta risposte generiche. Chiedete di lavorare **una regola alla volta**.
- Non fidatevi sulla parola: fate **eseguire** i casi e controllate voi i risultati con le regole.

**Round 2**, un esempio di partenza:

```text
@noleggio/tariffe.py per ogni regola R della docstring dimmi se il codice
la rispetta. Per ogni violazione dammi un caso: valori in ingresso, risultato
atteso secondo la regola e risultato che dà il codice. Esegui la funzione con
python3 per confermarlo. Non modificare nessun file.
```

**Round 4**, un esempio di partenza:

```text
Leggi le regole di @noleggio/comitive.py, @noleggio/orari.py e
@noleggio/valutazioni.py. Per ogni regola individua i casi limite: i valori
sui confini, quelli subito fuori, i valori speciali e gli arrotondamenti.
Aggiungi a @casi_limite.py un caso per ognuno, nello stesso formato, con il
risultato atteso ricavato dalle regole e non dal codice. Poi esegui
python3 prova_casi.py e spiegami ogni FALLITO: bug nel codice o atteso sbagliato?
Non modificare i file in noleggio/.
```

Se avanza tempo:

```text
Trasforma i casi di casi_limite.py in unit test in tests/test_casi_limite.py,
uno per ogni caso, con un nome che dica quale regola controlla. Eseguili.
```
