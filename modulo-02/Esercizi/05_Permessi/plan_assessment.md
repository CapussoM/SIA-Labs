# Assessment dei bug in Plan mode

Il progetto contiene diversi problemi, alcuni evidenti, altri nascosti. Vuoi un'analisi completa **senza** che nulla venga modificato.

Avvia Claude Code con `claude` in `music-analytics-api/`.

1. Entra in Plan mode: `/plan` oppure Shift+Tab finché vedi la modalità plan.
2. Chiedi: `fai un assessment dei bug e dei rischi di questo progetto. Non applicare correzioni: per ogni problema indica file, riga, gravità e una possibile soluzione.`
3. Chiedi: `riordina per impatto sugli utenti e segna i 3 da correggere per primi.`
4. Quando Claude presenta il piano, **non approvarlo**.
5. Controlla tu almeno due dei problemi segnalati aprendo i file.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** quanti dei problemi riesci a verificare? Claude ha trovato che il logging di `middleware.py` non viene mai attivato? Tieni l'elenco: serve in 07_Workflow.
