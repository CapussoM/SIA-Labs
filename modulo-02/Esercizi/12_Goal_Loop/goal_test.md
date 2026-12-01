# /goal: fai passare i test senza dire «vai avanti»

Con `/goal` fissi una condizione verificabile: Claude lavora turno dopo turno e, dopo ogni turno, un modello separato giudica se è raggiunta. In `music-analytics-api/tests_goal/` ci sono 5 test: 4 falliscono di proposito e descrivono funzionalità ancora da scrivere.

Parti puliti:

```sh
cd music-analytics-api
git status                 # deve essere pulito
python3 -m unittest discover -s tests_goal -v     # 4 test rossi
```

Avvia Claude Code con `claude` in `music-analytics-api/`. Passa in **Accept edits** o **Auto** con Shift+Tab: in Manual il goal si fermerebbe a ogni richiesta di permesso.

1. Imposta il traguardo (parte subito, non serve un altro prompt):
   `/goal python3 -m unittest discover -s tests_goal esce con 0, nessun file in tests_goal è modificato, anche i test in tests continuano a passare, oppure fermati dopo 12 turni`
2. Osserva l'indicatore `◎ /goal active` e i giudizi dopo ogni turno. Premi **Ctrl+O** per leggere il motivo.
3. A metà lavoro digita `/goal` senza argomenti: condizione, durata, turni, token, ultimo giudizio.
4. Quando il goal si chiude, controlla tu: `!git diff --stat` e `!python3 -m unittest discover -s tests_goal -v`.
5. Rispondi: quanti turni sono serviti? Claude ha toccato file che non ti aspettavi?

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Variante:** ripristina il progetto (`git restore . && git clean -fd .`) e ripeti con una condizione debole: `/goal sistema i test`. Cosa cambia? Claude prova a modificare i test invece del codice?

**Cosa osservare:** il valutatore non esegue comandi, legge solo la conversazione: la prova (l'esito dei test) deve comparire nell'output di Claude. Il vincolo «nessun file in tests_goal è modificato» chiude la scorciatoia più comoda.

**Per ripartire puliti:** da `music-analytics-api/` esegui `git restore . && git clean -fd .` per annullare le modifiche e cancellare i file nuovi (solo in questa cartella).
