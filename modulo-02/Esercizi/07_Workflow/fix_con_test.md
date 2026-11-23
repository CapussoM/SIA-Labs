# Esplora, pianifica, scrivi, consegna

Correggi uno dei bug trovati in `05_Permessi/plan_assessment.md` seguendo il workflow consigliato. Lavora su una copia con git:

```sh
cp -R music-analytics-api music-lab-fix
cd music-lab-fix
git init && git add . && git commit -m "Baseline"
python3 -m unittest discover -s tests -v
```

Start Claude Code with `claude` in `music-lab-fix/`, in modalità **Manual**.

1. Esplora: `leggi analytics.py e tests/test_analytics.py. Non scrivere codice.`
2. Pianifica: `calculate_average_tracks fallisce con una lista vuota. Proponi un piano: test che riproduce il bug, correzione minima, verifica.`
3. Prima il test: `scrivi un test che riproduce il bug ed eseguilo: deve fallire.`
4. Poi la correzione: `correggi il bug e riesegui tutti i test.` Approva le modifiche una per una.
5. Consegna: `crea un commit con un messaggio descrittivo.` Controlla con `!git log --oneline` e `!git show --stat`.

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** il test fallisce prima e passa dopo. Il commit contiene solo i file che ti aspettavi?
