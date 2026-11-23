# /goal, /loop o Stop hook?

Per ogni situazione scegli lo strumento più adatto e scrivi il comando che useresti.

| Strumento | Il turno successivo parte | Si ferma quando |
|---|---|---|
| `/goal` | appena finisce il turno precedente | traguardo raggiunto o impossibile, o `/goal clear` |
| `/loop` | quando scade l'intervallo | lo fermi tu, o Claude decide che è finito |
| Stop hook | appena finisce il turno precedente | lo decide il tuo script o prompt (nelle impostazioni, per tutte le sessioni) |

1. Vuoi che Claude completi la migrazione di `routes.py` finché tutti i test passano.
2. La pipeline di CI impiega 20 minuti: vuoi sapere quando finisce e, se fallisce, cosa si è rotto.
3. In tutto il team, nessuna sessione deve chiudersi con test rossi.
4. Vuoi ricordarti tra un'ora di aggiornare il README.
5. Vuoi che Claude aggiunga docstring a ogni funzione del progetto e si fermi quando ha finito.
6. Mentre lavori a mano, vuoi un controllo ogni 5 minuti che il linter sia pulito.
