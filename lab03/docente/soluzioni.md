# Soluzioni · SOLO DOCENTE

Due fasi, 34 bug. Stelle = punti: ★ evidente (1), ★★ va cercato (2), ★★★ insidioso (3).
Righe riferite ai file in `bicicitta/noleggio/`. La versione corretta è in `docente/corretto/`.

- **Fase 1 · Caccia ai bug**: 21 bug, 45 punti, in tariffe, cauzioni, fedeltà, tessere, abbonamenti.
- **Fase 2 · I casi limite**: 13 bug, 28 punti, in comitive, orari, valutazioni. Si trovano scrivendo test sui casi limite: la fase 2 si corregge con `docente/valuta_casi.py`.

Ogni bug ha un test con lo stesso codice in `docente/test_bug.py`, e ogni test fallisce solo per il suo bug.

## Fase 1 · Riepilogo

| Bug | ★ | File | Riga | Regola | In breve |
|---|---|---|---|---|---|
| A1 | ★ | tariffe.py | 46 | R1 | Il blocco iniziato non si paga |
| A2 | ★★ | tariffe.py | 55 | R3 | Il venerdì è trattato come weekend |
| A3 | ★★★ | tariffe.py | 50–56 | R5 | Tetto applicato prima della maggiorazione |
| A4 | ★★ | tariffe.py | 55 | R4 | Maggiorazione anche agli abbonati |
| A5 | ★ | tariffe.py | 7 | R5 | Tetto ebike 20,00 € invece di 25,00 € |
| B1 | ★★ | cauzioni.py | 43 | R3 | Penale solo sui minuti oltre la tolleranza |
| B2 | ★★★ | cauzioni.py | 45–49 | R4, R5 | Il tetto di 30 € si applica anche ai danni |
| B3 | ★ | cauzioni.py | 6 | R1 | Cauzione ebike 10,00 € invece di 100,00 € |
| B4 | ★ | cauzioni.py | 8 | R2 | Tolleranza abbonati 15 minuti invece di 20 |
| C1 | ★★ | fedelta.py | 30–34 | R3 | Il bonus viene moltiplicato |
| C2 | ★★★ | fedelta.py | dopo 28 | R4 | Bonus anche sui noleggi gratuiti |
| C3 | ★ | fedelta.py | 3 | R2 | Argento ×1,2 invece di ×1,5 |
| C4 | ★★★ | fedelta.py | 34 | R2 | round() invece dell'arrotondamento per difetto |
| D1 | ★★ | tessere.py | 25 | R4 | Gli spazi non vengono tolti |
| D2 | ★★★ | tessere.py | 37 | R2 | La prima cifra non entra nella somma |
| D3 | ★★ | tessere.py | dopo 34 | R1, R5 | Il secondo trattino non viene controllato |
| D4 | ★★★ | tessere.py | dopo 34 | R6 | Il codice di prova BC-000000-A è accettato |
| E1 | ★★ | abbonamenti.py | 28–29 | R1, R3 | A dicembre l'anno non avanza |
| E2 | ★★★ | abbonamenti.py | 31 | R2 | Febbraio sempre di 28 giorni |
| E3 | ★★★ | abbonamenti.py | 66 | R4 | Annuale dal 29 febbraio: errore |
| E4 | ★★ | abbonamenti.py | 63 | R3 | Trimestrale = 90 giorni invece di tre mesi |

Totale fase 1: 5 bug da ★, 8 da ★★, 8 da ★★★ = 45 punti.

## Fase 1 · Dettaglio

### tariffe.py · costo_noleggio

**A1 ★ · R1, riga 46.** `blocchi = minuti // MINUTI_BLOCCO` tronca: il blocco iniziato si perde, nonostante il commento dica il contrario.
Caso: `costo_noleggio(45, "bici", 1, False)` → atteso 200, ottenuto 100.
Correzione: `blocchi = minuti // 30`; `se minuti % 30 > 0 allora blocchi = blocchi + 1`.

**A2 ★★ · R3, riga 55.** `giorno >= 5` include il venerdì (5). Il weekend è 6 e 7.
Caso: `costo_noleggio(60, "bici", 5, False)` → atteso 200, ottenuto 240.
Correzione: `se giorno = 6 oppure giorno = 7 ...`.

**A3 ★★★ · R5, righe 50–56.** Il tetto viene applicato prima della maggiorazione: nel weekend un noleggio lungo supera il tetto. Il codice sembra ordinato, è l'ordine a essere sbagliato.
Caso: `costo_noleggio(420, "bici", 6, False)` → atteso 1200, ottenuto 1440.
Correzione: prima la maggiorazione, poi il tetto.

**A4 ★★ · R4, riga 55.** Manca la condizione «non abbonato»: gli abbonati pagano la maggiorazione.
Caso: `costo_noleggio(75, "bici", 6, True)` → atteso 200, ottenuto 240.
Correzione: `se (giorno = 6 oppure giorno = 7) e non abbonato ...`.

**A5 ★ · R5, riga 7.** Nel dizionario dei tetti l'ebike ha 2000 (20,00 €) invece di 2500 (25,00 €).
Caso: `costo_noleggio(900, "ebike", 1, False)` → atteso 2500, ottenuto 2000.
Correzione: `"ebike": 2500`.

### cauzioni.py · rimborso_cauzione

**B1 ★★ · R3, riga 43.** La penale si calcola solo sui minuti oltre i 10. La regola dice di contarli tutti, con un esempio esplicito.
Caso: `rimborso_cauzione("bici", 12, 0)` → atteso 4400, ottenuto 4900.
Correzione: `penale = minuti_ritardo * 50`.

**B2 ★★★ · R4 e R5, righe 45–49.** Il tetto di 30,00 € viene applicato a penale + danni, non alla sola penale: chi rompe la bici paga al massimo 30 €. Il codice sembra un'ottimizzazione innocua.
Caso: `rimborso_cauzione("bici", 0, 4000)` → atteso 1000, ottenuto 2000.
Correzione: limitare `penale` a 3000, poi `rimborso = cauzione - penale - danni`.

**B3 ★ · R1, riga 6.** Cauzione ebike 1000 (10,00 €) invece di 10000 (100,00 €). Un errore di battitura.
Caso: `rimborso_cauzione("ebike", 0, 0)` → atteso 10000, ottenuto 1000.
Correzione: `"ebike": 10000`.

**B4 ★ · R2, riga 8.** `TOLLERANZA_ABBONATI = 15`, la regola dice 20 minuti.
Caso: `rimborso_cauzione("bici", 18, 0, True)` → atteso 5000, ottenuto 4600 (nella versione dei team agisce anche B1).
Correzione: `TOLLERANZA_ABBONATI = 20`.

### fedelta.py · punti_guadagnati

**C1 ★★ · R3, righe 30–34.** Il bonus si aggiunge prima del moltiplicatore, quindi viene moltiplicato. Con il livello base non si nota (×1): anche il test del progetto è verde.
Caso: `punti_guadagnati(500, "oro", True)` → atteso 20, ottenuto 30.
Correzione: prima `punti = parte intera di (punti × moltiplicatore)`, poi `+ bonus`.

**C2 ★★★ · R4, dopo la riga 28.** Manca il controllo sulla spesa 0. Il codice dà comunque 0 punti base, quindi sembra corretto, ma il bonus arriva lo stesso. Un bug per assenza: non c'è una riga sbagliata da indicare.
Caso: `punti_guadagnati(0, "base", True)` → atteso 0, ottenuto 10.
Correzione: `se spesa <= 0 allora restituisci 0`, prima di tutto il resto.

**C3 ★ · R2, riga 3.** Moltiplicatore argento 1.2 invece di 1.5.
Caso: `punti_guadagnati(1000, "argento", False)` → atteso 15, ottenuto 12.
Correzione: `"argento": 1.5`.

**C4 ★★★ · R2, riga 34.** `round()` invece di `int()`: arrotonda al più vicino, non per difetto. Si vede solo con il platino e un numero dispari di euro, perché è l'unico moltiplicatore che dà mezzi punti; con gli altri livelli i test passano.
Caso: `punti_guadagnati(700, "platino", False)` → atteso 17, ottenuto 18.
Correzione: tenere solo la parte intera, come `Trunc` in Delphi.

### tessere.py · tessera_valida

**D1 ★★ · R4, riga 25.** Manca `strip()`: un codice con spazi prima o dopo viene rifiutato.
Caso: `tessera_valida("  BC-012345-P ")` → atteso True, ottenuto False.
Correzione: togliere gli spazi iniziali e finali prima dei controlli.

**D2 ★★★ · R2, riga 37.** `range(1, 6)` va da 1 a 5: la prima cifra (indice 0) non entra nella somma. Per chi viene da Delphi, dove le stringhe partono da 1, sembra giusto. Il test del progetto è verde perché usa un codice che comincia con 0.
Caso: `tessera_valida("BC-123456-V")`, l'esempio della documentazione → atteso True, ottenuto False.
Correzione: sommare le cifre dalla prima alla sesta, `range(0, 6)`.

**D3 ★★ · R1 e R5, dopo la riga 34.** Nessuno controlla che il decimo carattere sia un trattino: qualsiasi carattere va bene.
Caso: `tessera_valida("BC-012345/P")` → atteso False, ottenuto True.
Correzione: `se codice[9] <> "-" allora restituisci False`.

**D4 ★★★ · R6, dopo la riga 34.** Manca il controllo sul codice di prova: BC-000000-A ha la lettera giusta (somma 0 → A) e quindi passa.
Caso: `tessera_valida("BC-000000-A")` → atteso False, ottenuto True.
Correzione: `se cifre = "000000" allora restituisci False`.

### abbonamenti.py · scadenza_abbonamento

**E1 ★★ · R1 e R3, righe 28–29 di aggiungi_mesi.** Quando il mese supera 12 torna indietro di 12 ma l'anno non aumenta: l'abbonamento scade prima di cominciare.
Caso: `scadenza_abbonamento(date(2026, 12, 15), "mensile")` → atteso 2027-01-15, ottenuto 2026-01-15.
Correzione: `se mese > 12 allora mese = mese - 12; anno = anno + 1`.

**E2 ★★★ · R2, riga 31.** Usa la tabella fissa `GIORNI_NEL_MESE`, dove febbraio ha sempre 28 giorni, invece della funzione `giorni_nel_mese` che tiene conto dei bisestili. La funzione giusta è scritta poche righe sopra. Il test del progetto usa il 2026, che non è bisestile.
Caso: `scadenza_abbonamento(date(2028, 1, 31), "mensile")` → atteso 2028-02-29, ottenuto 2028-02-28.
Correzione: `ultimo = giorni_nel_mese(anno, mese)`.

**E3 ★★★ · R4, riga 66.** Il 29 febbraio dell'anno dopo non esiste: la funzione va in errore (`ValueError: day is out of range for month`).
Caso: `scadenza_abbonamento(date(2028, 2, 29), "annuale")` → atteso 2029-02-28, ottenuto un errore.
Correzione: come nel mensile, se il giorno non esiste si usa l'ultimo giorno del mese.

**E4 ★★ · R3, riga 63.** Il trimestrale aggiunge 90 giorni invece di tre mesi. Molte date coincidono (il test del progetto, dal 10 gennaio, passa), altre no.
Caso: `scadenza_abbonamento(date(2026, 3, 15), "trimestrale")` → atteso 2026-06-15, ottenuto 2026-06-13.
Correzione: `aggiungi_mesi(inizio, 3)`, come per il mensile.

### Falsi positivi probabili nella fase 1

Non sono bug, e valgono −1:

- `spesa // 100` in fedelta.py: scartare i centesimi è proprio la regola R1.
- `costo * MAGGIORAZIONE_WEEKEND // 100`: con importi multipli di 1,00 € il risultato è sempre esatto.
- L'assenza di controlli su minuti o danni negativi: nessuna regola li prevede.
- `codice.upper()` in tessere.py: serve proprio per R3.
- La funzione `aggiungi_mesi` usata sia dal mensile sia dal trimestrale: è giusto che sia condivisa.

## Fase 2 · Riepilogo

Qui conta il **caso di test**, non la riga: un bug vale se almeno un caso giusto della squadra lo fa emergere. `docente/valuta_casi.py` lo verifica da solo.

| Bug | ★ | File | Riga | Regola | Il caso limite che lo cattura |
|---|---|---|---|---|---|
| G1 | ★★ | comitive.py | 33 | R2 | `prezzo_comitiva(5, 1000)` → 4500 |
| G2 | ★★ | comitive.py | 31 | R3 | `prezzo_comitiva(10, 1000)` → 8000 |
| G3 | ★ | comitive.py | 6 | R4 | `prezzo_comitiva(0, 1000)` → ERRORE |
| G4 | ★★ | comitive.py | 26 | R4 | `prezzo_comitiva(30, 1000)` → 24000 |
| H1 | ★★ | orari.py | 32 | R1, R2 | `fascia_oraria("06:00")` → "giorno" |
| H2 | ★★ | orari.py | 34 | R2, R3 | `fascia_oraria("20:00")` → "sera" |
| H3 | ★★ | orari.py | 29 | R4 | `fascia_oraria("24:00")` → ERRORE |
| H4 | ★★ | orari.py | 29 | R4 | `fascia_oraria("10:60")` → ERRORE |
| H5 | ★★★ | orari.py | 19 | R4, R5 | `fascia_oraria("10:30:00")` → ERRORE |
| J1 | ★★ | valutazioni.py | 26 | R1 | `media_valutazioni([0, 4])` → 4.0 |
| J2 | ★★ | valutazioni.py | 26 | R1 | `media_valutazioni([5, 4])` → 4.5 |
| J3 | ★★★ | valutazioni.py | 21–28 | R3 | `media_valutazioni([7, 9])` → None |
| J4 | ★★★ | valutazioni.py | 30 | R2 | `media_valutazioni([3, 3, 3, 4])` → 3.3 |

Totale fase 2: 1 bug da ★, 9 da ★★, 3 da ★★★ = 28 punti.

Gli altri casi che li catturano: qualsiasi valore sul confine giusto. Per G1 anche 5 persone a qualsiasi prezzo; per H1 qualsiasi orario dalle 06:00 alle 06:59; per J4 qualsiasi media che finisce esattamente in ,25 (con ,75 `round` arrotonda già per eccesso e il bug non si vede).

## Fase 2 · Dettaglio

### comitive.py · prezzo_comitiva

**G1 ★★ · R2, riga 33.** `persone > 5` esclude il 5: «da 5 a 9, estremi compresi».
**G2 ★★ · R3, riga 31.** `persone > 10` esclude il 10: con 10 persone si applica il 10% invece del 20%.
**G3 ★ · R4, riga 6.** `MIN_PERSONE = 0`: una prenotazione per 0 persone viene accettata e costa 0.
**G4 ★★ · R4, riga 26.** `persone >= MAX_PERSONE` rifiuta anche 30, che invece è ammesso.

Sono i quattro confini classici: 5, 10, 1 e 30. Il caso giusto per ognuno è proprio il valore sul confine; 4, 9, 11 e 31 servono a controllare l'altra parte, ma da soli non catturano niente.

### orari.py · fascia_oraria

**H1 ★★ · R1–R2, riga 32.** `ore <= 6`: dalle 06:00 alle 06:59 risulta notte.
**H2 ★★ · R2–R3, riga 34.** `ore <= 20`: dalle 20:00 alle 20:59 risulta giorno.
**H3 ★★ · R4, riga 29.** `ore > 24`: "24:00" viene accettato e risulta sera.
**H4 ★★ · R4, riga 29.** `minuti > 60`: "10:60" viene accettato.
**H5 ★★★ · R4–R5, riga 19.** Manca il controllo della lunghezza: "10:30:00" o "10:301" passano perché i primi cinque caratteri sono giusti. "7:30" invece viene rifiutato lo stesso, perché il terzo carattere non è «:»: chi prova solo l'esempio della regola non trova il bug.

### valutazioni.py · media_valutazioni

**J1 ★★ · R1, riga 26.** `0 <= voto`: lo 0 conta e abbassa la media.
**J2 ★★ · R1, riga 26.** `voto < 5`: il 5 viene ignorato. Il test del progetto usa solo voti da 2 a 4.
**J3 ★★★ · R3, righe 21–28.** Il controllo «nessun voto» è fatto sulla lista intera e prima del filtro: la lista vuota dà None, ma una lista di soli voti fuori intervallo divide per zero (`ZeroDivisionError`). La regola dice esplicitamente che non deve mai andare in errore.
**J4 ★★★ · R2, riga 30.** `round(media, 1)`: in Python il mezzo si arrotonda al pari (3,25 → 3,2), la regola vuole per eccesso (3,3). È il bug più istruttivo della fase: la funzione di libreria «ovvia» non fa quello che dice la regola.

### Casi sbagliati frequenti nella fase 2

Valgono −1. `valuta_casi.py` li segnala come SBAGLIATO:

- `media_valutazioni([])` con atteso 0 o ERRORE: la regola dice None.
- `prezzo_comitiva(5, 999)` con atteso 4500: lo sconto si calcola sul totale e si arrotonda per difetto, 4995 − 499 = 4496.
- `fascia_oraria("06:00")` con atteso "notte": dalle 06:00 è giorno.
- `media_valutazioni([4, 4, 5])` con atteso 4.33: si arrotonda a una cifra, 4.3.
