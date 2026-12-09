# Lab 03 · Caccia ai bug a punti

A squadre, in due fasi. Nella **fase 1** si cercano i bug leggendo regole e codice; nella **fase 2** si scrivono test sui casi limite che li facciano emergere. Ogni fase ha un round **senza Claude** e uno **con Claude**. Non si corregge niente: al massimo si descrive la correzione in pseudocodice. Va bene anche per chi non programma in Python (per esempio chi lavora in Delphi o in HTML), perché le regole di business sono scritte per esteso sopra ogni funzione, il codice è volutamente semplice e i test si scrivono come righe di una tabella.

**Durata:** circa 1 ora e 40. Le due fasi si possono fare anche in due momenti diversi. **Squadre:** da 2 a 4 persone, fino a 4 squadre (il tabellone ne prevede 4).

## Cosa deve far vedere

1. **Leggere il codice contro le regole è lento e si perdono pezzi.** Nel round 1 i team trovano i bug evidenti e quasi mai quelli insidiosi: l'ordine di due operazioni, un indice che parte da 1, un anno bisestile, un arrotondamento, una riga che manca.
2. **I test verdi non dimostrano niente.** I test del progetto passano tutti, e alcuni passano proprio perché usano i casi in cui il bug non si vede.
3. **I bug stanno sui confini, e un test ben scelto li trova senza leggere il codice.** Nella fase 2 conta scegliere i valori giusti: 5 e 10 persone, le 06:00 e le 20:00, la lista di soli voti sbagliati.
4. **Con Claude, usato bene, si arriva a tutti i bug e a tutti i casi limite.** Il metodo che funziona è lavorare una regola alla volta e far eseguire ogni caso. Una domanda generica trova meno e porta più falsi allarmi.

## Materiali

| Percorso | Per chi | Contenuto |
|---|---|---|
| `bicicitta/` | Team | Il progetto, con i bug. Python senza dipendenze. |
| `bicicitta/casi_limite.py` | Team | Il file dove si scrivono i test della fase 2 |
| `bicicitta/prova_casi.py` | Team | Esegue i test della fase 2 e dice OK o FALLITO |
| `schede/regole-del-gioco.md` | Team | Le due fasi, come si dichiara un bug, come si scrive un test, punteggio, prompt |
| `schede/foglio-risposte.md` | Team | Una riga per ogni bug della fase 1 |
| `schede/tabellone.md` | Docente | Bug trovati per team e round, punteggi, prompt migliori |
| `docente/soluzioni.md` | **Solo docente** | I 34 bug: riga, regola, caso che lo dimostra, correzione |
| `docente/valuta_casi.py` | **Solo docente** | Dà i punti della fase 2 eseguendo i test di una squadra |
| `docente/test_bug.py` | **Solo docente** | Un test per ogni bug |
| `docente/corretto/`, `docente/varianti/` | **Solo docente** | La versione senza bug e le 13 versioni con un solo bug della fase 2 |

> I team non devono vedere `docente/`. Date loro solo la cartella `bicicitta/` e le schede per i team, per esempio copiandole in una cartella a parte o in uno zip.

## Il progetto

8 funzioni, 34 bug, 73 punti.

| Fase | File | Funzione | Bug | Punti |
|---|---|---|---|---|
| 1 | `noleggio/tariffe.py` | `costo_noleggio` | 5 | 9 |
| 1 | `noleggio/cauzioni.py` | `rimborso_cauzione` | 4 | 7 |
| 1 | `noleggio/fedelta.py` | `punti_guadagnati` | 4 | 9 |
| 1 | `noleggio/tessere.py` | `tessera_valida` | 4 | 10 |
| 1 | `noleggio/abbonamenti.py` | `scadenza_abbonamento` | 4 | 10 |
| 2 | `noleggio/comitive.py` | `prezzo_comitiva` | 4 | 7 |
| 2 | `noleggio/orari.py` | `fascia_oraria` | 5 | 11 |
| 2 | `noleggio/valutazioni.py` | `media_valutazioni` | 4 | 10 |

Ogni bug viola una sola regola ed è indipendente dagli altri: correggerne uno non ne nasconde né ne rivela un altro. Nella fase 2 i casi normali funzionano: i bug si vedono solo sui confini.

## Preparazione (prima della lezione, 5 min)

Dalla cartella `lab03`:

```sh
cd bicicitta && python3 -m unittest discover -s tests -v && cd ..   # 37 test verdi
python3 docente/test_bug.py bicicitta                               # 34 test falliti, uno per bug
python3 docente/test_bug.py docente/corretto                        # tutti verdi
```

Distribuisci `bicicitta/` e le schede per i team. Prepara il tabellone alla lavagna o su uno schermo.

## Svolgimento

| Fase | Durata | Cosa succede |
|---|---|---|
| Introduzione | 5' | Squadre, apertura del progetto in VS Code, regole del gioco. Lancia insieme i test: tutti verdi. **Non dire quanti bug ci sono.** |
| Round 1 🧠 | 20' | Fase 1 senza Claude. I team leggono le regole e il codice dei primi cinque file e provano i casi con `prova.py`. |
| Punteggi | 3' | Ritira o fotografa i fogli, dai i punti con `docente/soluzioni.md`. Annuncia solo i punteggi, poi rivela: «I bug sono 21, per 45 punti». |
| Round 2 🤖 | 15' | Fase 1 con Claude, stesso codice, stesso foglio. Contano solo i bug nuovi. |
| Pausa e introduzione fase 2 | 5' | Cosa sono i casi limite, come si scrive una riga di `casi_limite.py`, come si legge `prova_casi.py`. |
| Round 3 🧠 | 15' | Fase 2 senza Claude: i team scrivono test per `comitive`, `orari`, `valutazioni`. Alla fine copiano il file in `casi_limite_round3.py`. |
| Round 4 🤖 | 15' | Fase 2 con Claude: aggiungono i test mancanti nello stesso file. |
| Punteggi e debrief | 15' | `valuta_casi.py` per ogni squadra, poi le domande qui sotto e, alla fine, le soluzioni. |

### Come giudicare la fase 1

Il bug è valido se il caso del team dà un risultato diverso da quello che la regola richiede. Se hai un dubbio, lancia il caso con `prova.py` oppure confrontalo con `docente/soluzioni.md`. Un caso diverso dal tuo va bene, se dimostra lo stesso bug. Una dichiarazione su un comportamento che rispetta le regole vale −1.

### Come giudicare la fase 2

Fatti dare dalle squadre i due file, `casi_limite_round3.py` e `casi_limite.py`, poi dalla cartella `lab03`:

```sh
python3 docente/valuta_casi.py <cartella squadra>/casi_limite_round3.py
python3 docente/valuta_casi.py <cartella squadra>/casi_limite.py --prima <cartella squadra>/casi_limite_round3.py
```

Il primo comando dà i punti del round 3, il secondo quelli del round 4 (solo i bug nuovi). Per ogni test lo script dice se è **SBAGLIATO** (risultato atteso contrario alle regole, −1), **ok** e quali bug cattura, oppure **fuori gara** (una funzione della fase 1). Un test cattura un bug quando, eseguito sulla versione con quel solo bug, dà un risultato diverso da quello atteso.

### Se qualche bug resta scoperto

Succede, di solito quando un team chiede «ci sono bug?» o «scrivi dei test» senza indicare il metodo. Alla fine, davanti a tutti, lancia Claude con i prompt di `regole-del-gioco.md` e cronometra.

## Debrief

1. **Il confronto.** Punti nei round senza Claude e con Claude, in entrambe le fasi. Quali bug sono rimasti fuori senza Claude? Di solito i ★★★.
2. **Perché quelli.** Bug di ordine (A3, C1), di assenza (C2, D3, D4), di confine (A2, D2), di casi rari (E2, E3, E4), di arrotondamento (C4, J4). Chi programma in Delphi ha visto qualcosa di strano in `range(1, 6)`? E in `round()`?
3. **I test verdi.** Perché i test del progetto non trovavano niente? Guardate `test_base_primo_del_mese`, `test_codice_valido`, `test_mensile_fine_gennaio`, `test_trimestrale` e `test_media_semplice`: ognuno passa usando proprio un caso in cui il bug non si vede.
4. **I casi limite.** Quali valori avete scelto nel round 3, e quali vi ha suggerito Claude nel round 4? Chi ha testato 5 e 10 persone, e non solo 7? Chi ha provato una lista di soli voti sbagliati?
5. **Gli attesi sbagliati.** Quanti test SBAGLIATI? Nascono da una regola letta male, anche quando li scrive Claude: è il motivo per cui una persona deve controllare gli attesi.
6. **Il prompt.** Cosa ha funzionato? Di solito: una regola alla volta, i casi eseguiti, l'atteso ricavato dalle regole e non dal codice.
7. **Dal test al lavoro vero.** Ogni riga di `casi_limite.py` è un unit test: valori in ingresso e risultato atteso. È il ponte con il workflow «prima il test» del blocco 07 della presentazione: si scrivono i casi limite prima del codice, e Claude scrive il codice che li fa passare.

## Varianti

- **Solo la fase 2 (45 min):** introduzione 5', round 3 15', round 4 15', punteggi e debrief 10'. Va bene come esercizio a sé sui test.
- **Più corto per la fase 1 (35 min):** round 1 di 15 minuti su tre file (tariffe, cauzioni, fedeltà), round 2 di 10 minuti su tutti e cinque.
- **Più competitivo:** nella fase 1 i team dichiarano i bug a voce durante il round, il docente risponde sì o no e aggiorna il tabellone in diretta.
- **Unit test veri:** a fine round 4 chiedete a Claude di trasformare `casi_limite.py` in `tests/test_casi_limite.py` con `unittest`. Eseguiti sulla versione dei team, i test che falliscono sono proprio i bug catturati.
