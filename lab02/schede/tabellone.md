# Tabellone

## Tempi

| Round | Modalità | Gruppo | Modulo | Tempo | Falsi positivi (+3 min) | Totale | Trovato? |
|---|---|---|---|---|---|---|---|
| 1 | 🤖 Claude | A | rimborsi | | | | |
| 1 | 🤖 Claude | B | fedelta | | | | |
| 1 | 🤖 Claude | C | prezzi | | | | |
| 2 | 🧠 Senza AI | A | fedelta | | | | |
| 2 | 🧠 Senza AI | B | prezzi | | | | |
| 2 | 🧠 Senza AI | C | rimborsi | | | | |

## Il prompt ingenuo (round con Claude)

`@festival/<modulo>.py c'è un bug in questo file? Trovalo. Leggi solo questo file.`

| Gruppo | Modulo | Ha trovato il bug vero? | Quanti «bug» falsi ha segnalato? | Ha citato una regola di business? |
|---|---|---|---|---|
| A | rimborsi | | | |
| B | fedelta | | | |
| C | prezzi | | | |

## Il prompt più utile

| Gruppo | Prompt | Perché ha funzionato |
|---|---|---|
| A | | |
| B | | |
| C | | |

## Confronto per modulo

| Modulo | Sabotato da | Con Claude (gruppo, tempo) | Senza AI (gruppo, tempo) | Differenza |
|---|---|---|---|---|
| prezzi | A | C · | B · | |
| rimborsi | B | A · | C · | |
| fedelta | C | B · | A · | |
