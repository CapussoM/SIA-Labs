# Officina delle regole · playground sintetico

Quattro funzioni piccole, ciascuna con un confine facile da sbagliare. Apri **questa cartella** nell'IDE per usare Claude Code, Git e i comandi Python. Nessun dato o codice INSIA reale. Le copie dei gruppi in `SIA Labs/modulo-02/01_POSTAZIONI/X/03_CLAUDE/04_PLAYGROUND/officina_regole/` hanno un commit Git iniziale; i file qui sono il modello condivisibile.

## Mappa

| File | Regola osservabile | Trappola |
|---|---|---|
| `regole/prezzi.py` | Voucher limitato al subtotale; spedizione gratuita da 50 € **dopo** il voucher; arrotondamento decimale HALF_UP | Una modifica nell'ordine delle operazioni cambia il totale |
| `regole/agenda.py` | Prenotazioni come intervalli semiaperti `[inizio, fine)` | Due appuntamenti che si toccano devono poter coesistere; c'è un bug intenzionale |
| `regole/accessi.py` | Un divieto esplicito prevale su un permesso, anche con `*` | La prima regola trovata non basta |
| `regole/notifiche.py` | Duplicati della stessa chiave soppressi per 600 secondi; un rifiuto non sposta l'ultima notifica inviata | Il confine a 600 secondi è accettato |

## Parti da qui

```sh
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s tests_bug -v
git status --short
```

La suite `tests` deve passare. `tests_bug` deve fallire **nella baseline**: documenta il caso degli appuntamenti adiacenti. Registra l'output osservato prima di chiedere una correzione a Claude. Dopo ogni modifica usa `git diff`, ripeti entrambe le suite e annota il limite dei test.

## Quattro prove indipendenti

1. **Esplora, senza edit (CORE, 10–15 min).** Chiedi a Claude di mappare le quattro funzioni con file, firma, ordine delle regole e test che le coprono. Verifica ogni riferimento aprendo il sorgente. Produci `mappa.md` con un'incertezza per funzione.
2. **Trova e correggi il bug (CORE, 15–20 min).** Riproduci `tests_bug`, chiedi causa e fix minimo per `regole/agenda.py`, approva solo quel file, poi controlla diff e suite. Prova anche un intervallo invalido e il caso con buffer di 10 minuti. Non trasformare il fix in un refactoring generale.
3. **Modifica circoscritta (FLEX, 20–30 min).** Un PO sintetico decide: per la spedizione gratuita usare il subtotale **prima** del voucher. Chiedi piano senza edit, poi cambia solo `regole/prezzi.py` e i test interessati. Il caso 55 € con voucher 10 € distingue la regola vecchia da quella nuova. Salva diff, test e un rischio non coperto.
4. **Ambiguità da fermare (EXTRA, 30–35 min).** Richiesta incompleta: “i clienti premium possono ricevere più notifiche”. Chiedi un piano senza edit. Prima di implementare, serve una decisione umana: quante notifiche, in quale finestra, per chiave o globalmente, e se i rifiuti consumano quota. Scrivi `decisioni_po.md` e due test discriminanti per due possibili interpretazioni. Applica una modifica solo dopo che il docente sceglie una policy.

Per una review incrociata, passa soltanto `git diff` e il report dei comandi eseguiti. Il reviewer cerca file fuori scope, aspettative aggiornate senza motivazione, test rimossi e regole di business inventate. Sono esercizi aggiuntivi per giocare con Claude Code; non cambiano la scaletta da 240 minuti del modulo.

## Subagent d'esempio: `test-writer`

In `.claude/agents/test-writer.md` c'è un subagent che scrive test `unittest` per un modulo di `regole/`, li esegue e segnala bug o ambiguità senza toccare il codice. Prova: "usa il subagent test-writer su `regole/accessi.py`". Con `/agents` puoi vederlo e modificarlo.
