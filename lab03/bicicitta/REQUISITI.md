# Requisiti di BiciCittà

Le regole di business di ogni funzione, raccolte in un solo posto. Sono le stesse scritte nella docstring sopra ogni funzione, nella cartella `noleggio/`: fanno fede quelle, non il codice.

Gli importi sono in centesimi: `1200` vuol dire 12,00 €.

## `costo_noleggio` · noleggio/tariffe.py · fase 1

Calcola il costo di un noleggio, in centesimi.

**Parametri**

| Nome | Significato |
|---|---|
| `minuti` | durata del noleggio in minuti interi (0 o più) |
| `mezzo` | "bici" oppure "ebike" |
| `giorno` | giorno della settimana: 1 = lunedì, 2 = martedì, ..., 5 = venerdì, 6 = sabato, 7 = domenica |
| `abbonato` | True se il cliente ha un abbonamento attivo |

**Regole**

- **R1** Si paga a blocchi di 30 minuti: 1,00 € a blocco per la bici, 2,00 € a blocco per la ebike. Ogni blocco iniziato si paga intero: 31 minuti sono 2 blocchi, 45 minuti sono 2 blocchi.
- **R2** Gli abbonati non pagano i primi 15 minuti di ogni noleggio. Un noleggio di 15 minuti o meno è gratuito; oltre, i blocchi si contano sulla durata meno 15 minuti (40 minuti -> 25 -> 1 blocco).
- **R3** Il sabato e la domenica il costo aumenta del 20%.
- **R4** La maggiorazione del weekend non si applica agli abbonati.
- **R5** Un singolo noleggio non costa mai più del tetto: 12,00 € per la bici, 25,00 € per la ebike. Il tetto vale sul costo finale, maggiorazione del weekend compresa.
- **R6** Un mezzo diverso da "bici" ed "ebike" è un errore (ValueError).

## `rimborso_cauzione` · noleggio/cauzioni.py · fase 1

Calcola quanto della cauzione si restituisce al cliente, in centesimi.

**Parametri**

| Nome | Significato |
|---|---|
| `mezzo` | "bici" oppure "ebike" |
| `minuti_ritardo` | minuti di ritardo nella riconsegna (0 se puntuale) |
| `danni` | costo dei danni rilevati, in centesimi (0 se nessuno) |
| `abbonato` | True se il cliente ha un abbonamento attivo (False se omesso) |

**Regole**

- **R1** La cauzione versata è di 50,00 € per la bici e 100,00 € per la ebike.
- **R2** Un ritardo fino a 10 minuti compresi è tollerato: nessuna penale. Per gli abbonati la tolleranza è di 20 minuti compresi.
- **R3** Oltre la tolleranza, la penale è di 0,50 € per OGNI minuto di ritardo, contando anche quelli tollerati: 12 minuti di ritardo costano 6,00 €, non 1,00 €.
- **R4** La penale per il ritardo non supera mai 30,00 €. Il tetto vale solo per la penale, non per i danni.
- **R5** I danni si trattengono per intero dalla cauzione.
- **R6** Il rimborso non è mai negativo: se penale e danni superano la cauzione si restituisce 0 (la differenza si addebita a parte).

## `punti_guadagnati` · noleggio/fedelta.py · fase 1

Calcola i punti fedeltà guadagnati con un noleggio.

**Parametri**

| Nome | Significato |
|---|---|
| `spesa` | importo pagato per il noleggio, in centesimi |
| `livello` | "base", "argento", "oro" oppure "platino" |
| `primo_del_mese` | True se è il primo noleggio del cliente nel mese |

**Regole**

- **R1** Si guadagna 1 punto per ogni euro intero speso; i centesimi non contano (spesa di 7,90 € -> 7 punti).
- **R2** I punti di R1 si moltiplicano per il livello del cliente: base x1, argento x1,5, oro x2, platino x2,5. Il risultato si arrotonda sempre per difetto (7 punti x 2,5 = 17,5 -> 17).
- **R3** Il primo noleggio del mese dà 10 punti di bonus. Il bonus si aggiunge DOPO il moltiplicatore: non si moltiplica.
- **R4** Un noleggio gratuito (spesa 0) non dà punti, e nemmeno il bonus del primo noleggio del mese.
- **R5** Un livello diverso da quelli elencati è un errore (ValueError).

## `tessera_valida` · noleggio/tessere.py · fase 1

Dice se un codice tessera è valido (True) oppure no (False).

**Parametri**

| Nome | Significato |
|---|---|
| `codice` | il codice scritto dal cliente o letto dal lettore, come testo |

**Regole**

- **R1** Formato: "BC-", poi 6 cifre, poi "-", poi una lettera di controllo. In tutto 11 caratteri. Esempio: BC-123456-V
- **R2** La lettera di controllo si calcola così: si sommano TUTTE le 6 cifre, si prende il resto della divisione per 26 e lo si converte in lettera (0 = A, 1 = B, ..., 25 = Z). Esempio: 1+2+3+4+5+6 = 21 -> V, quindi BC-123456-V è valido.
- **R3** Maiuscole e minuscole sono equivalenti: bc-123456-v è valido.
- **R4** Gli spazi all'inizio e alla fine si ignorano (spesso il codice viene copiato da un'email o da un foglio di calcolo).
- **R5** Qualsiasi altro formato non è valido: la funzione restituisce False e non solleva errori.
- **R6** BC-000000-A è il codice di prova del costruttore dei lettori: ha la lettera giusta, ma non è mai una tessera valida.

## `scadenza_abbonamento` · noleggio/abbonamenti.py · fase 1

Calcola la data di scadenza di un abbonamento. L'abbonamento vale fino al giorno di scadenza compreso.

**Parametri**

| Nome | Significato |
|---|---|
| `inizio` | data di inizio (datetime.date) |
| `tipo` | "mensile", "trimestrale" oppure "annuale" |

**Regole**

- **R1** Il mensile scade lo stesso giorno del mese successivo: 10 marzo 2026 -> 10 aprile 2026; 15 dicembre 2026 -> 15 gennaio 2027.
- **R2** Se quel giorno non esiste nel mese di scadenza, scade l'ultimo giorno di quel mese: 31 gennaio 2026 -> 28 febbraio 2026, 31 gennaio 2028 -> 29 febbraio 2028 (il 2028 è bisestile).
- **R3** Il trimestrale scade lo stesso giorno di tre mesi dopo, con la stessa regola R2: 15 marzo 2026 -> 15 giugno 2026, 30 novembre 2026 -> 28 febbraio 2027.
- **R4** L'annuale scade lo stesso giorno dell'anno successivo. Chi inizia il 29 febbraio scade il 28 febbraio dell'anno dopo.
- **R5** Un tipo diverso da quelli elencati è un errore (ValueError).

## `prezzo_comitiva` · noleggio/comitive.py · fase 2

Calcola il prezzo totale di una prenotazione di gruppo, in centesimi.

**Parametri**

| Nome | Significato |
|---|---|
| `persone` | numero di persone nel gruppo |
| `prezzo_unitario` | prezzo del noleggio per una persona, in centesimi |

**Regole**

- **R1** Il prezzo base è persone x prezzo unitario.
- **R2** Da 5 a 9 persone, estremi compresi, si applica uno sconto del 10%.
- **R3** Da 10 persone in su lo sconto è del 20%.
- **R4** Una prenotazione va da 1 a 30 persone, estremi compresi. Fuori da questo intervallo è un errore (ValueError).
- **R5** Lo sconto si calcola sul prezzo base e si arrotonda per difetto al centesimo.

## `fascia_oraria` · noleggio/orari.py · fase 2

Restituisce la fascia oraria di un orario: "notte", "giorno" o "sera".

**Parametri**

| Nome | Significato |
|---|---|
| `orario` | un orario come testo, nel formato "HH:MM" (per esempio "07:30") |

**Regole**

- **R1** Notte: dalle 00:00 alle 05:59 compresi.
- **R2** Giorno: dalle 06:00 alle 19:59 compresi.
- **R3** Sera: dalle 20:00 alle 23:59 compresi.
- **R4** Il formato è esattamente "HH:MM": due cifre, i due punti, due cifre. Ore da 00 a 23, minuti da 00 a 59.
- **R5** Qualsiasi altro testo è un errore (ValueError), per esempio "7:30" con una sola cifra per le ore.

## `media_valutazioni` · noleggio/valutazioni.py · fase 2

Calcola la media delle valutazioni di una stazione.

**Parametri**

| Nome | Significato |
|---|---|
| `voti` | una lista di numeri interi (le stelle date dai clienti) |

**Regole**

- **R1** Valgono solo i voti da 1 a 5, estremi compresi. Gli altri si ignorano (errori di inserimento dell'app vecchia).
- **R2** La media si arrotonda a una cifra decimale, con il mezzo per eccesso: 4,25 -> 4,3 e 4,35 -> 4,4.
- **R3** Se non resta nessun voto valido, perché la lista è vuota o perché tutti i voti sono fuori intervallo, il risultato è None. La funzione non deve mai andare in errore.
