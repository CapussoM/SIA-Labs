# calcolaSpedizione — il costo di spedizione

## Funzione
`calcolaSpedizione(ordine)`: calcola il costo di spedizione di un ordine.

## Input
Un oggetto `ordine` con i campi:

| Campo | Tipo | Valori ammessi |
|---|---|---|
| `pesoKg` | numero | > 0 |
| `totaleCarrello` | numero | euro |
| `destinazione` | stringa | `"ITALIA"` \| `"UE"` \| `"EXTRA_UE"` |
| `cliente` | stringa | `"STANDARD"` \| `"PREMIUM"` |
| `express` | booleano | `true` \| `false` |
| `isole` | booleano | `true` \| `false` |

## Regole di business, nell'ordine
Le regole si applicano nell'ordine da R1 a R10: gli errori bloccano il calcolo.

- **R1** — `pesoKg` oltre 50 → errore `PESO_ECCESSIVO`.
- **R2** — Express verso `EXTRA_UE` → errore `EXPRESS_NON_DISPONIBILE`.
- **R3** — Tariffa base: ITALIA 5 €, UE 12 €, EXTRA_UE 25 €.
- **R4** — Oltre i 2 kg, ogni kg o frazione di kg costa 1,50 € in ITALIA e 3 € altrove.
- **R5** — Isole: +4 €, solo se la destinazione è ITALIA; altrove il campo si ignora.
- **R6** — Express raddoppia il costo calcolato fin qui.
- **R7** — Gratis se il carrello è ≥ 50 € in ITALIA o ≥ 100 € in UE, mai EXTRA_UE. Se è express, si paga solo il supplemento express.
- **R8** — Cliente PREMIUM: −20 % sul costo, ma non se il pacco pesa più di 30 kg.
- **R9** — Costo minimo 4,50 €, salvo quando il costo è zero.
- **R10** — Arrotonda a 2 decimali, la metà per eccesso.

## Output
`{ costo, gratuita, errore }`

- `costo`: euro, 2 decimali
- `gratuita`: `true` solo se `costo` è 0
- `errore`: `null`, oppure il codice di errore (e allora `costo` e `gratuita` sono `null`)

## Esempio
UE, 4,5 kg, carrello da 80 €, cliente PREMIUM, express, isole false
→ `{ costo: 33.60, gratuita: false, errore: null }`
