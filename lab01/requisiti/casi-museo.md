# Casi di prova — calcolaBiglietto

I campi non indicati valgono: `residente = false`, `studente = false`, `gruppo = 1`, `mostra = false`.

| # | Input | Atteso | Regola in gioco |
|---|---|---|---|
| 1 | 70 anni · DOM 17:30 · residente · gruppo 12 · mostra | `13.50 SENIOR` | R6, R7, R9 |
| 2 | 22 anni · MAR 10:15 · studente · residente | `7.00 STUDENTE` | R5, R7 |
| 3 | 40 anni · SAB 17:00 · mostra | `17.60 SERALE` | R6 confine 17:00 |
| 4 | 15 anni · MER 17:45 · residente | `5.50 RIDOTTO` | R6 non conviene |
| 5 | 4 anni · VEN 11:00 · residente · gruppo 15 · mostra | `0.00 GRATUITO` | R4, R8 |
| 6 | 12 anni · GIO 18:01 | `errore FUORI_ORARIO` | R2 confine |
| 7 | 30 anni · LUN 10:00 | `errore MUSEO_CHIUSO` | R1 |
