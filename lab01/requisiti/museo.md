# calcolaBiglietto — l'ingresso al museo

## Funzione
`calcolaBiglietto(visita)`: calcola il prezzo del biglietto d'ingresso al museo per una persona.

## Input
Un oggetto `visita` con i campi:

| Campo | Tipo | Valori ammessi |
|---|---|---|
| `eta` | intero | ≥ 0 |
| `giorno` | stringa | `"LUN"` … `"DOM"` |
| `orario` | stringa | `"HH:MM"`, 24 ore |
| `residente` | booleano | `true` \| `false` |
| `studente` | booleano | `true` \| `false` |
| `gruppo` | intero | ≥ 1, persone prenotate |
| `mostra` | booleano | `true` \| `false`, mostra temporanea |

## Regole di business, nell'ordine
Le regole si applicano nell'ordine da R1 a R10: gli errori bloccano il calcolo.

- **R1** — Lunedì il museo è chiuso → errore `MUSEO_CHIUSO`.
- **R2** — Ingresso dalle 09:00 alle 18:00 incluse, altrimenti errore `FUORI_ORARIO`.
- **R3** — Prezzo del giorno: 15 € da martedì a venerdì, 18 € sabato e domenica.
- **R4** — Per età: sotto i 6 anni `GRATUITO`; da 6 a 17 `RIDOTTO` a metà prezzo; da 65 `SENIOR` a 10 € fissi; altrimenti `INTERO`.
- **R5** — Studenti da 18 a 25 anni inclusi: tariffa `STUDENTE` a 9 €. Fuori da questa fascia il campo si ignora.
- **R6** — Dalle 17:00 tariffa `SERALE`: prezzo del giorno −30 %, solo se costa meno della tariffa già trovata.
- **R7** — Residenti: −2 € da martedì a venerdì. Mai sotto zero, mai sulla tariffa `GRATUITO`.
- **R8** — Mostra temporanea: +5 €, tranne con tariffa `GRATUITO`.
- **R9** — Gruppi da 10 persone in su: −10 % sul prezzo finale.
- **R10** — Arrotonda a 2 decimali, la metà per eccesso.

## Output
`{ prezzo, tariffa, errore }`

- `prezzo`: euro per una persona, 2 decimali
- `tariffa`: `GRATUITO`, `RIDOTTO`, `SENIOR`, `STUDENTE`, `SERALE` o `INTERO`
- `errore`: `null`, oppure il codice di errore (e allora gli altri campi sono `null`)

## Esempio
70 anni, DOM alle 17:30, residente, gruppo di 12, con mostra
→ `{ prezzo: 13.50, tariffa: "SENIOR", errore: null }`
