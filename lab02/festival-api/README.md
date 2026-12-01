# Festival API

Backend della biglietteria del **Festival Valle Aurea 2026** (10–12 luglio): prezzi dei biglietti, rimborsi e programma fedeltà.

## Avvio rapido

Serve solo Python 3.10 o successivo, nessuna dipendenza esterna.

```sh
python3 -m unittest discover -s tests -v
```

## Struttura

| Percorso | Contenuto |
|---|---|
| `festival/prezzi.py` | Prezzo di un ordine di biglietti |
| `festival/rimborsi.py` | Rimborsi per annullamento, rinvio o rinuncia |
| `festival/fedelta.py` | Punti e livelli del programma fedeltà |
| `festival/ordini.py` | Elaborazione completa di un ordine |
| `festival/calendario.py` | Giornate e date del festival |
| `festival/catalogo.py` | Line-up e settori |
| `festival/report.py` | Report di vendita |
| `festival/importi.py` | Utilità per gli importi in euro |
| `docs/` | Documentazione di progetto, commerciale e legale |
| `tests/` | Test automatici |

La documentazione parte da [docs/README.md](docs/README.md).
