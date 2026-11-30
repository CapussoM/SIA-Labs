# Il bug della media

Un collega segnala un bug strano: la funzione `calculate_average_tracks()` restituisce valori sbagliati. Con 3 album da 10, 12 e 8 tracce restituisce **30** invece della media attesa, **10**.

La versione con il bug è in `01_Understand/ex2_bug.py`.

Avvia Claude Code con `claude` nella cartella `01_Understand/`.

1. Chiedi l'analisi: `analizza @ex2_bug.py e trova i bug in calculate_average_tracks(). Non modificare ancora nulla.`
2. Chiedi la correzione: `correggi il bug`. Leggi il diff prima di approvarlo.
3. Verifica tu: `!python3 -c "from ex2_bug import calculate_average_tracks as f; print(f([{'track_count': 10}, {'track_count': 12}, {'track_count': 8}]))"` deve stampare `10.0`.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** Claude ha notato anche che con una lista vuota la funzione corretta divide per zero? Se non l'ha fatto, chiediglielo: è lo stesso problema che ritroverai in `07_Workflow/fix_con_test.md`.
