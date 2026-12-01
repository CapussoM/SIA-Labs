# Guida allo sviluppo

## Ambiente

- Python 3.10 o successivo.
- Nessuna dipendenza esterna: non aggiungere pacchetti senza approvazione del responsabile tecnico.
- Editor consigliato: VS Code con l'estensione Python.

## Test

```sh
python3 -m unittest discover -s tests -v
```

- Ogni modifica a una regola di business deve avere un test che la verifica.
- I test usano solo `unittest`. Niente `pytest`, per restare senza dipendenze.
- I nomi dei test descrivono il caso in italiano: `test_rinuncia_senza_assicurazione`.

## Convenzioni di codice

- Nomi di variabili e funzioni in italiano, in `snake_case`.
- Costanti in maiuscolo in testa al modulo.
- Funzioni brevi: se una funzione supera le 40 righe, valuta di dividerla.
- Docstring su ogni funzione pubblica: cosa riceve, cosa restituisce.
- Gli errori di business sono valori (`{'errore': 'CODICE'}`), non eccezioni.

## Convenzioni sugli importi

- Tutti gli importi sono `Decimal`. Per convertire un numero usa `festival.importi.euro`.
- Gli importi mostrati al cliente si arrotondano **al centesimo, con la metà per eccesso** (`festival.importi.arrotonda`). Il prezzo unitario si arrotonda prima di moltiplicarlo per la quantità, così il totale corrisponde sempre a quello che il cliente vede riga per riga.
- Le percentuali sono `Decimal` tra 0 e 1: `Decimal('0.20')` vuol dire 20 %.

## Quale documento vale

Le regole cambiano durante l'anno. Quando due documenti non sono d'accordo:

1. vale la **decisione più recente** presa da un comitato (vedi `docs/verbali/`);
2. poi i documenti ufficiali dell'edizione in corso (listino, CGV, programma fedeltà);
3. i documenti in `docs/archivio/` **non valgono più**: servono solo come storico.

Le FAQ per i clienti sono semplificate: non usarle come specifica.

## Git

- Un branch per ogni modifica: `feature/<descrizione>` o `fix/<descrizione>`.
- Messaggi di commit in italiano, all'imperativo: «Aggiunge il tetto alle commissioni».
- Pull request con almeno una revisione. Il revisore controlla che la modifica rispetti i documenti di business, non solo che i test passino.

## Checklist di revisione

- [ ] I test passano.
- [ ] C'è un test per ogni regola toccata.
- [ ] Gli importi usano `Decimal` e `arrotonda`.
- [ ] Nessun `print` dimenticato.
- [ ] La docstring è aggiornata.
- [ ] La modifica è coerente con l'ultimo verbale del comitato competente.

## Rilascio

Il rilascio è manuale: il responsabile tecnico crea un tag `vAAAA.MM.N` su `main` e i progetti `festival-web` e `festival-desk` aggiornano la dipendenza. Durante i giorni del festival (10–12 luglio) i rilasci sono congelati salvo emergenze.

## Logging

La libreria non scrive log: è compito dei progetti che la usano. Se ti serve fare debug in locale usa il debugger dell'editor, non `print`.
