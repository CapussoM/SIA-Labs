# Lab 03 · Caccia ai bug a punti

A squadre, sullo stesso codice: un round **senza Claude** e un round **con Claude**. Si cercano i bug, non si correggono: al massimo si descrive la correzione in pseudocodice. Va bene anche per chi non programma in Python (per esempio chi lavora in Delphi o in HTML), perché le regole di business sono scritte per esteso sopra ogni funzione e il codice è volutamente semplice.

**Durata:** 45–50 minuti. **Squadre:** da 2 a 4 persone, fino a 4 squadre (il tabellone ne prevede 4).

## Cosa deve far vedere

1. **Leggere il codice contro le regole è lento e si perdono pezzi.** Nel round 1 i team trovano i bug evidenti (valori sbagliati, condizioni mancanti) e quasi mai quelli insidiosi: l'ordine di due operazioni, un indice che parte da 1, un anno bisestile, una riga che manca.
2. **I test verdi non dimostrano niente.** I test del progetto passano tutti, e alcuni passano proprio perché usano i casi in cui il bug non si vede (livello base, codice che comincia con 0, anno non bisestile).
3. **Con Claude, usato bene, si arriva a tutti i bug.** Il metodo che funziona è controllare una regola alla volta e far eseguire ogni caso. Una domanda generica («ci sono bug?») trova meno bug e più falsi allarmi.

## Materiali

| Percorso | Per chi | Contenuto |
|---|---|---|
| `bicicitta/` | Team | Il progetto, con i bug. Python senza dipendenze. |
| `schede/regole-del-gioco.md` | Team | Round, come si dichiara un bug, punteggio, consigli per il round 2 |
| `schede/foglio-risposte.md` | Team | Una riga per ogni bug dichiarato |
| `schede/tabellone.md` | Docente | Bug trovati per team e round, punteggio, prompt migliori |
| `docente/soluzioni.md` | **Solo docente** | I 16 bug: riga, regola, caso che lo dimostra, correzione |
| `docente/test_bug.py` | **Solo docente** | Un test per ogni bug |
| `docente/corretto/` | **Solo docente** | La versione senza bug |

> I team non devono vedere `docente/`. Date loro solo la cartella `bicicitta/` e le due schede, per esempio copiandole in una cartella a parte o in uno zip.

## Il progetto

5 funzioni, 16 bug, 35 punti.

| File | Funzione | Bug | Punti |
|---|---|---|---|
| `noleggio/tariffe.py` | `costo_noleggio` | 4 | 8 |
| `noleggio/cauzioni.py` | `rimborso_cauzione` | 3 | 6 |
| `noleggio/fedelta.py` | `punti_guadagnati` | 3 | 6 |
| `noleggio/tessere.py` | `tessera_valida` | 3 | 7 |
| `noleggio/abbonamenti.py` | `scadenza_abbonamento` | 3 | 8 |

Ogni bug viola una sola regola ed è indipendente dagli altri: correggerne uno non ne nasconde né ne rivela un altro.

## Preparazione (prima della lezione, 5 min)

Dalla cartella `lab03`:

```sh
cd bicicitta && python3 -m unittest discover -s tests -v && cd ..   # 23 test verdi
python3 docente/test_bug.py bicicitta                               # 16 test falliti, uno per bug
python3 docente/test_bug.py docente/corretto                        # tutti verdi
```

Distribuisci `bicicitta/` e le schede. Prepara il tabellone alla lavagna o su uno schermo.

## Svolgimento

| Fase | Durata | Cosa succede |
|---|---|---|
| Introduzione | 5' | Squadre, apertura del progetto in VS Code, lettura delle regole del gioco. Lancia insieme i test: tutti verdi. **Non dire quanti bug ci sono.** |
| Round 1 🧠 | 20' | Senza Claude. I team leggono le regole, il codice e provano i casi con `prova.py`. |
| Correzione round 1 | 3' | Ritira o fotografa i fogli. Dai i punti con `docente/soluzioni.md`. Annuncia solo i punteggi, **non quali bug sono stati trovati**. Poi rivela: «I bug sono 16, per 35 punti». |
| Round 2 🤖 | 15' | Con Claude Code, stesso codice, stesso foglio. Contano solo i bug nuovi. Primo prompt libero: annota chi parte con «ci sono bug?». |
| Correzione e debrief | 10' | Punteggi finali, poi le domande qui sotto. |

### Come giudicare una dichiarazione

Il bug è valido se il caso del team dà un risultato diverso da quello che la regola richiede. Se hai un dubbio, lancia il caso con `prova.py` oppure confrontalo con il caso in `docente/soluzioni.md`. Un caso diverso dal tuo va bene, se dimostra lo stesso bug.

Una dichiarazione su un comportamento che rispetta le regole vale −1. In fondo a `soluzioni.md` trovi i falsi positivi più probabili.

### Se nel round 2 qualche bug resta scoperto

Succede, di solito quando un team chiede «ci sono bug?» invece di controllare regola per regola. Alla fine, davanti a tutti, lancia Claude con il prompt di `regole-del-gioco.md` su tutti i file, e cronometra:

```text
Per ogni funzione in noleggio/ controlla una per una le regole R della sua
docstring. Per ogni violazione dammi un caso con valori in ingresso, risultato
atteso e risultato ottenuto, ed eseguilo con python3 per confermarlo.
Non modificare nessun file.
```

## Debrief

1. **Il confronto.** Quanti punti nel round 1 e quanti nel round 2? Quali bug sono rimasti fuori nel round 1? Di solito sono i ★★★: A3, B2, C2, D2, E2, E3.
2. **Perché quelli.** Erano bug di ordine (A3, C1), di assenza (C2, D3), di confine (A2, D2) o di casi rari (E2, E3). Chi programma in Delphi ha visto qualcosa di strano in `range(1, 6)`?
3. **I test verdi.** Perché i test del progetto non li hanno trovati? Guardate `test_base_primo_del_mese`, `test_codice_valido` e `test_mensile_fine_gennaio`: ognuno passa usando proprio il caso in cui il bug non si vede.
4. **Il prompt.** Cosa ha funzionato nel round 2? Chi ha chiesto di controllare regola per regola ha trovato di più. Chi ha fatto eseguire i casi ha avuto meno falsi positivi.
5. **Fiducia.** Qualcuno ha dichiarato un bug solo perché l'aveva detto Claude, senza provarlo?
6. **Dal bug al test.** Ogni caso del foglio risposte è già un test: valori in ingresso e risultato atteso. È il ponte con il workflow «prima il test» del blocco 07 della presentazione.

## Varianti

- **Più corto (35 min):** round 1 di 15 minuti su tre file soli (tariffe, cauzioni, fedeltà) e round 2 di 10 minuti su tutti e cinque.
- **Più competitivo:** i team dichiarano i bug a voce durante il round, il docente risponde sì o no e aggiorna il tabellone in diretta.
- **Con il test:** nel round 2 chiedete a Claude di trasformare ogni caso in un test in un file nuovo (`tests/test_bug_trovati.py`) e di eseguirlo. I test devono fallire: è la prova del bug.
