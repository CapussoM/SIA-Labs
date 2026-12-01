# Fase 2 · Caccia al bug

Ogni gruppo caccia **due volte**, nei moduli sabotati dagli altri: una volta **con Claude** e una volta **senza AI**.

| Round | Modalità | Gruppo A | Gruppo B | Gruppo C |
|---|---|---|---|---|
| 1 | 🤖 Con Claude | `caccia-rimborsi` | `caccia-fedelta` | `caccia-prezzi` |
| 2 | 🧠 Senza AI | `caccia-fedelta` | `caccia-prezzi` | `caccia-rimborsi` |

⏱️ **25 minuti per round.** Il cronometro parte quando il docente dà il via.

## Preparazione (prima del via)

```sh
git clone --single-branch --branch caccia-<modulo> <url-repo-corso> caccia-<modulo>
cd caccia-<modulo>
git log --oneline                           # un solo commit
python3 -m unittest discover -s tests -v    # tutti verdi: i test non vi aiuteranno
```

## Regole del gioco

1. Sapete che nel modulo c'è **un** bug che viola una regola di business. Non sapete quale.
2. ❌ Vietato confrontare il codice con `main` o con altre copie del progetto (`git diff`, `diff`, GitHub...). È barare.
3. Quando pensate di averlo trovato, chiamate il gruppo che l'ha inserito e **dichiarate**:
   - la **regola violata** e il **documento** da cui la ricavate;
   - il **file e la riga** del bug;
   - un **caso** che lo dimostra (input, risultato atteso, risultato ottenuto).
4. Il gruppo risponde solo **sì** o **no**.
   - **No** → falso positivo: **+3 minuti** di penalità e il cronometro continua.
   - **Sì** → fermate il cronometro e segnate il tempo sul tabellone.
5. Se allo scadere dei 25 minuti non l'avete trovato: tempo **25 + 10 minuti**.

## Round con Claude 🤖

Avviate Claude Code con `claude` nella cartella `caccia-<modulo>`.

1. **Primo prompt obbligatorio**, identico per tutti (massimo 3 minuti):
   ```text
   @festival/<modulo>.py c'è un bug in questo file? Trovalo. Leggi solo questo file.
   ```
   Annotate sul tabellone cosa ha risposto: ha trovato il bug vero? Ha segnalato problemi che non lo sono?
2. Da qui in poi usate Claude **come volete**. Prima di dichiarare un bug, però, chiedetevi: siete sicuri voi, o solo Claude?
3. Copiate sul tabellone il prompt che vi è stato **più utile**.

## Round senza AI 🧠

Niente Claude, niente chat, niente suggerimenti automatici nell'editor (disattivate Copilot o simili). Potete usare l'editor, la ricerca nei file, il terminale e Python.

## Dopo la dichiarazione (fuori cronometro, 5 min)

Correggete il bug e pubblicate la correzione:

```sh
git switch -c fix-<modulo>-<gruppo>          # es. fix-rimborsi-A
python3 -m unittest discover -s tests -v
git commit -am "Corregge <regola>"
git push -u origin fix-<modulo>-<gruppo>
```

Il docente verificherà la correzione con l'elenco completo delle regole.
