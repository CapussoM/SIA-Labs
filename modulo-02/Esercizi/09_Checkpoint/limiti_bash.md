# Cosa il rewind non annulla

Il rewind ripristina le modifiche fatte da Claude con i suoi strumenti di modifica, **non** quelle fatte da comandi di shell. Verificalo in sicurezza su una copia con git:

```sh
cp -R music-analytics-api music-lab-limiti
cd music-lab-limiti && git init && git add . && git commit -m "Baseline"
```

Start Claude Code with `claude` in `music-lab-limiti/`.

1. `aggiungi una docstring alla funzione get_albums in routes.py` (modifica con lo strumento di edit)
2. `esegui questo comando: echo "# file creato da shell" > creato_da_shell.txt` (modifica via shell)
3. Esc Esc e torna a prima del messaggio 1, ripristinando codice e conversazione.
4. Controlla: `!git status`. La docstring è sparita? E `creato_da_shell.txt`?
5. Ripristina la copia con git: `!git clean -n` per vedere cosa verrebbe rimosso, poi decidi tu.

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** i checkpoint sono un annulla rapido e locale; git è la storia permanente. Prima di compiti con comandi distruttivi, fai un commit.
