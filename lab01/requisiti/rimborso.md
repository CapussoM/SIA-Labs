# calcolaRimborso — le spese di trasferta

## Funzione
`calcolaRimborso(trasferta)`: calcola il rimborso delle spese di una trasferta.

## Input
Un oggetto `trasferta` con i campi:

| Campo | Tipo | Valori ammessi |
|---|---|---|
| `giorni` | intero | ≥ 1 |
| `ruolo` | stringa | `"IMPIEGATO"` \| `"QUADRO"` \| `"DIRIGENTE"` |
| `mezzo` | stringa | `"AUTO_PROPRIA"` \| `"TRENO"` \| `"AEREO"` |
| `km` | numero | distanza totale |
| `costoBiglietto` | numero | euro, 0 se in auto |
| `estero` | booleano | `true` \| `false` |
| `pernottamenti` | lista di numeri | euro, uno per notte |
| `pasti` | lista di numeri | euro, uno per pasto |

## Regole di business, nell'ordine
Le regole si applicano nell'ordine da R1 a R9: gli errori bloccano il calcolo.

- **R1** — Più pernottamenti di `giorni − 1` → errore `PERNOTTAMENTI_NON_VALIDI`.
- **R2** — AEREO con km fino a 300 inclusi → errore `AEREO_NON_AUTORIZZATO`.
- **R3** — AUTO_PROPRIA: 0,30 €/km fino a 500 km, 0,20 €/km oltre. TRENO e AEREO: il `costoBiglietto`.
- **R4** — Ogni notte rimborsata fino a 90 € in Italia e 130 € all'estero; per DIRIGENTE il tetto sale del 50 %.
- **R5** — Al massimo 2 pasti per giorno: se sono di più, si tengono i più costosi.
- **R6** — Ogni pasto rimborsato fino a 25 €; QUADRO e DIRIGENTE fino a 30 €.
- **R7** — Diaria di 20 € al giorno, solo all'estero e solo per trasferte di almeno 2 giorni.
- **R8** — Tetto totale: IMPIEGATO 1.500 €, QUADRO 2.500 €, DIRIGENTE nessuno. Se superato, rimborso = tetto e `tagliato` = `true`.
- **R9** — Arrotonda a 2 decimali, la metà per eccesso.

## Output
`{ rimborso, dettaglio, tagliato, errore }`

- `rimborso`: euro, 2 decimali
- `dettaglio`: `{ viaggio, alloggio, pasti, diaria }`, importi prima del tetto totale
- `tagliato`: `true` se è scattato il tetto
- `errore`: `null`, oppure il codice di errore

## Esempio
IMPIEGATO, 3 giorni, auto, 620 km, Italia, notti [110, 80], pasti [18, 32, 22, 15, 27]
→ rimborso 449.00, tagliato false · dettaglio: viaggio 174, alloggio 170, pasti 105, diaria 0
