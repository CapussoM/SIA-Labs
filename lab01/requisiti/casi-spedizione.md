# Casi di prova — calcolaSpedizione

I campi non indicati valgono: `express = false`, `isole = false`, `cliente = "STANDARD"`.

| # | Input | Atteso | Regola in gioco |
|---|---|---|---|
| 1 | ITALIA · 3,2 kg · carrello 60 € · STANDARD · isole | `costo 0.00`, `gratuita true` | R7 gratuità |
| 2 | UE · 4,5 kg · carrello 80 € · PREMIUM · express | `costo 33.60` | R4, R6, R8 |
| 3 | ITALIA · 1 kg · carrello 20 € · PREMIUM | `costo 4.50` | R9 minimo |
| 4 | EXTRA_UE · 35 kg · carrello 500 € · PREMIUM | `costo 124.00` | R8 oltre 30 kg |
| 5 | ITALIA · 2 kg · carrello 50 € · STANDARD · express | `costo 5.00` | R7 con express |
| 6 | EXTRA_UE · 2 kg · carrello 0 € · STANDARD · express | `errore EXPRESS_NON_DISPONIBILE` | R2 errore |
