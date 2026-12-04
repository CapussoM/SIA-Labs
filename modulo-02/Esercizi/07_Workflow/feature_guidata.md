# Progetto guidato · Dal requisito al commit

Una funzionalità nuova, dall'inizio alla fine, con il workflow del blocco 07: **esplora, pianifica, scrivi, consegna**. Il codice lo scrive Claude. Tu fai il lavoro che conta: chiarisci il requisito, controlli il piano, approvi o rifiuti ogni modifica e verifichi le prove.

Durata: 30–35 minuti. Lavora in coppia: uno guida Claude, l'altro controlla il requisito e prende appunti. A metà vi scambiate.

## Il requisito (dal cliente)

> «Per ogni artista vorremmo una pagina di statistiche: quanti album ha, quante tracce in tutto, la media di tracce per album e il suo album più lungo.»

## I criteri di accettazione

Scriveteli voi, in italiano, **prima** di aprire Claude. Ecco i primi, completateli:

| # | Caso | Risultato atteso |
|---|---|---|
| 1 | `GET /artists/1/stats` (AC/DC: 10 e 8 tracce) | 2 album, 18 tracce, media 9.0, album più lungo «For Those About To Rock» |
| 2 | `GET /artists/99/stats` (non esiste) | 404 con un messaggio di errore |
| 3 | Un artista senza album | 0 album, 0 tracce, media 0, nessun album più lungo, nessun errore |
| 4 | Due album con lo stesso numero di tracce | ? (decidetelo voi) |
| 5 | La media | ? (quanti decimali?) |

## I passi

Avvia Claude Code con `claude` in `music-analytics-api/`, in modalità **Manual** (Shift+Tab finché non la vedi sotto il prompt).

1. **Branch.** `crea un branch chiamato statistiche-artista`
2. **Esplora.** `leggi @routes.py @analytics.py @models.py e spiegami come aggiungeresti le statistiche di un artista. Non scrivere ancora codice.`
3. **Pianifica.** Passa in **Plan mode** e incolla il requisito e la vostra tabella dei criteri. Chiedi: `scrivi un piano: una funzione calculate_artist_stats in analytics.py, un endpoint GET /artists/<id>/stats in routes.py, e un test per ogni criterio in tests/test_analytics.py`. Leggete il piano: copre tutti i criteri? Se no, correggetelo prima di approvarlo (Ctrl+G lo apre nell'editor).
4. **Prima i test.** `scrivi solo i test, eseguili e mostrami che falliscono`
5. **Poi il codice.** `ora scrivi il codice che li fa passare e riesegui tutti i test`. Leggete ogni diff prima di approvarlo.
6. **Consegna.** `crea un commit con un messaggio chiaro`. Controllate voi con `!git log --oneline -3` e `!git show --stat`.

I test si lanciano con `python3 -m unittest discover -s tests -v`. Non serve Flask: i test controllano la funzione in `analytics.py`.

**Cosa osservare:**

- Quante domande vi ha fatto Claude sui casi 4 e 5? Se non ve le ha fatte, che scelta ha preso da solo?
- Il piano copriva tutti i criteri al primo colpo?
- Ogni criterio è diventato un test? È la prova che il requisito è rispettato, anche fra sei mesi.

**Per ripartire puliti:** torna al branch di partenza con `git switch -`, poi `git branch -D statistiche-artista`.
