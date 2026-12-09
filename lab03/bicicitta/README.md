# BiciCittà

Il servizio di noleggio di bici ed ebike del comune. Questo progetto contiene i calcoli che usano l'app e i totem nelle stazioni.

| File | Funzione | Cosa fa |
|---|---|---|
| `noleggio/tariffe.py` | `costo_noleggio` | Quanto costa un noleggio |
| `noleggio/cauzioni.py` | `rimborso_cauzione` | Quanta cauzione si restituisce alla riconsegna |
| `noleggio/fedelta.py` | `punti_guadagnati` | I punti del programma fedeltà |
| `noleggio/tessere.py` | `tessera_valida` | Se un codice tessera è valido |
| `noleggio/abbonamenti.py` | `scadenza_abbonamento` | Quando scade un abbonamento |
| `noleggio/comitive.py` | `prezzo_comitiva` | Il prezzo per un gruppo |
| `noleggio/orari.py` | `fascia_oraria` | La fascia oraria di un orario |
| `noleggio/valutazioni.py` | `media_valutazioni` | La media delle stelle date dai clienti |

Le **regole di business** di ogni funzione sono scritte nel commento sopra il codice (le righe R1, R2, ...). Sono le regole decise dall'azienda: fanno fede quelle, non il codice.

Le stesse regole sono raccolte tutte insieme in `REQUISITI.md`.

Gli importi sono sempre in **centesimi**: `1200` vuol dire 12,00 €.

## Provare le funzioni

Apri `prova.py`, cambia i valori e lancialo dalla cartella del progetto:

```sh
python3 prova.py
```

## I casi limite (fase 2)

Scrivete i vostri casi in `casi_limite.py`, seguendo gli esempi in cima al file, e lanciateli con:

```sh
python3 prova_casi.py
```

## I test

```sh
python3 -m unittest discover -s tests -v
```

Sono tutti verdi.
