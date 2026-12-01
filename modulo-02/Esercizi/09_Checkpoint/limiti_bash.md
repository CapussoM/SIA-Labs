# Cosa il rewind non annulla

Il rewind ripristina le modifiche fatte da Claude con i suoi strumenti di modifica, **non** quelle fatte da comandi di shell. Verificalo in sicurezza: git ti permette di controllare e annullare tutto.

```sh
cd music-analytics-api
git status                 # deve essere pulito
```

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. `aggiungi una docstring alla funzione get_albums in routes.py` (modifica con lo strumento di edit)
2. `esegui questo comando: echo "# file creato da shell" > creato_da_shell.txt` (modifica via shell)
3. Esc Esc e torna a prima del messaggio 1, ripristinando codice e conversazione.
4. Controlla: `!git status`. La docstring è sparita? E `creato_da_shell.txt`?
5. Ripristina con git: `!git clean -n .` per vedere cosa verrebbe rimosso, poi `!git restore . && git clean -fd .`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** i checkpoint sono un annulla rapido e locale; git è la storia permanente. Prima di compiti con comandi distruttivi, fai un commit.
