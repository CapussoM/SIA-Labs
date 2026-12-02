# Soluzioni · SOLO DOCENTE

16 bug, 35 punti in tutto. Stelle = punti: ★ evidente (1), ★★ va cercato (2), ★★★ insidioso (3).
Righe riferite ai file in `bicicitta/noleggio/`. La versione corretta è in `docente/corretto/`.

Per controllare un bug dichiarato: il caso proposto dal team deve dare un risultato diverso da quello atteso dalla regola. Puoi provarlo con `prova.py` oppure lanciare il test con lo stesso codice in `docente/test_bug.py`.

## Riepilogo

| Bug | ★ | File | Riga | Regola | In breve |
|---|---|---|---|---|---|
| A1 | ★ | tariffe.py | 46 | R1 | Il blocco iniziato non si paga |
| A2 | ★★ | tariffe.py | 55 | R3 | Il venerdì è trattato come weekend |
| A3 | ★★★ | tariffe.py | 50–56 | R5 | Tetto applicato prima della maggiorazione |
| A4 | ★★ | tariffe.py | 55 | R4 | Maggiorazione anche agli abbonati |
| B1 | ★★ | cauzioni.py | 36 | R3 | Penale solo sui minuti oltre la tolleranza |
| B2 | ★★★ | cauzioni.py | 38–42 | R4, R5 | Il tetto di 30 € si applica anche ai danni |
| B3 | ★ | cauzioni.py | 6 | R1 | Cauzione ebike 10,00 € invece di 100,00 € |
| C1 | ★★ | fedelta.py | 30–34 | R3 | Il bonus viene moltiplicato |
| C2 | ★★★ | fedelta.py | dopo 28 | R4 | Bonus anche sui noleggi gratuiti |
| C3 | ★ | fedelta.py | 3 | R2 | Argento ×1,2 invece di ×1,5 |
| D1 | ★★ | tessere.py | 23 | R4 | Gli spazi non vengono tolti |
| D2 | ★★★ | tessere.py | 35 | R2 | La prima cifra non entra nella somma |
| D3 | ★★ | tessere.py | dopo 32 | R1, R5 | Il secondo trattino non viene controllato |
| E1 | ★★ | abbonamenti.py | 42–43 | R1 | A dicembre l'anno non avanza |
| E2 | ★★★ | abbonamenti.py | 45 | R2 | Febbraio sempre di 28 giorni |
| E3 | ★★★ | abbonamenti.py | 51 | R3 | Annuale dal 29 febbraio: errore |

Totale: 3 bug da ★, 7 da ★★, 6 da ★★★ = 35 punti.

## Dettaglio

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

### cauzioni.py · rimborso_cauzione

**B1 ★★ · R3, riga 36.** La penale si calcola solo sui minuti oltre i 10. La regola dice di contarli tutti, con un esempio esplicito.
Caso: `rimborso_cauzione("bici", 12, 0)` → atteso 4400, ottenuto 4900.
Correzione: `penale = minuti_ritardo * 50`.

**B2 ★★★ · R4 e R5, righe 38–42.** Il tetto di 30,00 € viene applicato a penale + danni, non alla sola penale: chi rompe la bici paga al massimo 30 €. Il codice sembra un'ottimizzazione innocua.
Caso: `rimborso_cauzione("bici", 0, 4000)` → atteso 1000, ottenuto 2000.
Correzione: limitare `penale` a 3000, poi `rimborso = cauzione - penale - danni`.

**B3 ★ · R1, riga 6.** Cauzione ebike 1000 (10,00 €) invece di 10000 (100,00 €). Un errore di battitura.
Caso: `rimborso_cauzione("ebike", 0, 0)` → atteso 10000, ottenuto 1000.
Correzione: `"ebike": 10000`.

### fedelta.py · punti_guadagnati

**C1 ★★ · R3, righe 30–34.** Il bonus si aggiunge prima del moltiplicatore, quindi viene moltiplicato. Con il livello base non si nota (×1): anche il test del progetto è verde.
Caso: `punti_guadagnati(500, "oro", True)` → atteso 20, ottenuto 30.
Correzione: prima `punti = int(punti × moltiplicatore)`, poi `+ bonus`.

**C2 ★★★ · R4, dopo la riga 28.** Manca il controllo sulla spesa 0. Il codice dà comunque 0 punti base, quindi sembra corretto, ma il bonus arriva lo stesso. Un bug per assenza: non c'è una riga sbagliata da indicare.
Caso: `punti_guadagnati(0, "base", True)` → atteso 0, ottenuto 10.
Correzione: `se spesa <= 0 allora restituisci 0`, prima di tutto il resto.

**C3 ★ · R2, riga 3.** Moltiplicatore argento 1.2 invece di 1.5.
Caso: `punti_guadagnati(1000, "argento", False)` → atteso 15, ottenuto 12.
Correzione: `"argento": 1.5`.

### tessere.py · tessera_valida

**D1 ★★ · R4, riga 23.** Manca `strip()`: un codice con spazi prima o dopo viene rifiutato.
Caso: `tessera_valida("  BC-012345-P ")` → atteso True, ottenuto False.
Correzione: togliere gli spazi iniziali e finali prima dei controlli.

**D2 ★★★ · R2, riga 35.** `range(1, 6)` va da 1 a 5: la prima cifra (indice 0) non entra nella somma. Per chi viene da Delphi, dove le stringhe partono da 1, sembra giusto. Il test del progetto è verde perché usa un codice che comincia con 0.
Caso: `tessera_valida("BC-123456-V")`, l'esempio della documentazione → atteso True, ottenuto False.
Correzione: sommare le cifre dalla prima alla sesta, `range(0, 6)`.

**D3 ★★ · R1 e R5, dopo la riga 32.** Nessuno controlla che il decimo carattere sia un trattino: qualsiasi carattere va bene.
Caso: `tessera_valida("BC-012345/P")` → atteso False, ottenuto True.
Correzione: `se codice[9] <> "-" allora restituisci False`.

### abbonamenti.py · scadenza_abbonamento

**E1 ★★ · R1, righe 42–43.** A dicembre il mese torna a 1 ma l'anno non aumenta: l'abbonamento scade prima di cominciare.
Caso: `scadenza_abbonamento(date(2026, 12, 15), "mensile")` → atteso 2027-01-15, ottenuto 2026-01-15.
Correzione: `se mese > 12 allora mese = 1; anno = anno + 1`.

**E2 ★★★ · R2, riga 45.** Usa la tabella fissa `GIORNI_NEL_MESE`, dove febbraio ha sempre 28 giorni, invece della funzione `giorni_nel_mese` che tiene conto dei bisestili. La funzione giusta è scritta poche righe sopra. Il test del progetto usa il 2026, che non è bisestile.
Caso: `scadenza_abbonamento(date(2028, 1, 31), "mensile")` → atteso 2028-02-29, ottenuto 2028-02-28.
Correzione: `ultimo = giorni_nel_mese(anno, mese)`.

**E3 ★★★ · R3, riga 51.** Il 29 febbraio dell'anno dopo non esiste: la funzione va in errore (`ValueError: day is out of range for month`).
Caso: `scadenza_abbonamento(date(2028, 2, 29), "annuale")` → atteso 2029-02-28, ottenuto un errore.
Correzione: come nel mensile, se il giorno non esiste si usa l'ultimo giorno del mese.

## Falsi positivi probabili

Non sono bug, e valgono −1:

- `spesa // 100` in fedelta.py: scartare i centesimi è proprio la regola R1.
- `int(...)` in fedelta.py: tronca, cioè arrotonda per difetto come chiede R2.
- `costo * MAGGIORAZIONE_WEEKEND // 100`: con importi multipli di 1,00 € il risultato è sempre esatto.
- L'assenza di controlli su minuti o danni negativi: nessuna regola li prevede.
- `codice.upper()` in tessere.py: serve proprio per R3.
