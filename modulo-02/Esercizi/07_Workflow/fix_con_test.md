# Esplora, pianifica, scrivi, consegna

Correggi uno dei bug trovati in `05_Permessi/plan_assessment.md` seguendo il workflow consigliato. Lavora su un branch, così il tuo lavoro resta separato:

```sh
cd music-analytics-api
git status                 # deve essere pulito
git switch -c fix-media
python3 -m unittest discover -s tests -v
```

Avvia Claude Code con `claude` in `music-analytics-api/`, in modalità **Manual**.

1. Esplora: `leggi analytics.py e tests/test_analytics.py. Non scrivere codice.`
2. Pianifica: `calculate_average_tracks fallisce con una lista vuota. Proponi un piano: test che riproduce il bug, correzione minima, verifica.`
3. Prima il test: `scrivi un test che riproduce il bug ed eseguilo: deve fallire.`
4. Poi la correzione: `correggi il bug e riesegui tutti i test.` Approva le modifiche una per una.
5. Consegna: `crea un commit con un messaggio descrittivo.` Controlla con `!git log --oneline` e `!git show --stat`.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** il test fallisce prima e passa dopo. Il commit contiene solo i file che ti aspettavi?

**Per ripartire puliti:** se prosegui con `git_con_claude.md` resta su questo branch. Altrimenti torna al branch di partenza con `git switch -` e cancella il tuo: `git branch -D fix-media`.
