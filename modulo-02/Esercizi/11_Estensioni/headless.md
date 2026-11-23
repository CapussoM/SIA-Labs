# Claude in uno script

Con `-p` Claude esegue un prompt senza sessione interattiva, stampa la risposta ed esce. Lavora in `music-analytics-api/` (meglio se inizializzato con git).

1. Una domanda secca:
   `claude -p "riassumi in 3 punti cosa fa questo progetto"`
2. Dati via pipe:
   `cat routes.py | claude -p "elenca gli endpoint in una tabella metodo, percorso, descrizione"`
3. Salva il risultato:
   `claude -p "elenca le funzioni senza test" > senza_test.txt`
4. Output strutturato:
   `claude -p "elenca i file .py" --output-format json`

**Cosa osservare:** in modalità headless non ci sono prompt di permesso interattivi, quindi Claude non modifica file a meno che tu non lo abbia autorizzato in anticipo. È la base per automazioni e pipeline di CI.
