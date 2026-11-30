# Casi di prova — calcolaRimborso

I campi non indicati valgono: `estero = false`, `pernottamenti = []`, `pasti = []`, `costoBiglietto = 0`, `km = 0`.

| # | Input | Atteso | Regola in gioco |
|---|---|---|---|
| 1 | IMPIEGATO · 3 gg · auto 620 km · notti [110, 80] · pasti [18, 32, 22, 15, 27] | `rimborso 449.00` | R3, R4, R6 |
| 2 | QUADRO · 2 gg · treno 89,90 € · notti [95] · pasti [35, 28, 12] | `rimborso 249.90` | R6 tetto quadro |
| 3 | DIRIGENTE · 4 gg · aereo 1.200 km, 640 € · estero · notti [210, 180, 150] | `rimborso 1245.00` | R4 +50 %, R7 |
| 4 | IMPIEGATO · 1 g · treno 30 € · pasti [12, 20, 26] | `rimborso 75.00` | R5 max 2 pasti |
| 5 | IMPIEGATO · 10 gg · aereo 2.000 km, 900 € · estero · 9 notti da 140 | `rimborso 1500.00`, `tagliato true` | R8 tetto |
| 6 | IMPIEGATO · 1 g · aereo 250 km | `errore AEREO_NON_AUTORIZZATO` | R2 |
