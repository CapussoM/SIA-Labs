# Caccia al bug senza regole

Un collega dell'amministrazione segnala che alcuni artisti ricevono pagamenti **sbagliati**, ma non sa dire quali né perché. La funzione responsabile è `calculate_monthly_payout` in `ex3_royalties.py`: calcola quanto pagare a un artista per gli ascolti del mese.

Il codice gira, è leggibile e sembra sensato. Vediamo se Claude trova il problema avendo **solo il codice**.

Avvia Claude Code con `claude` nella cartella `01_Understand/`.

1. Chiedi:
   `@ex3_royalties.py alcuni artisti ricevono pagamenti sbagliati. C'è un bug in calculate_monthly_payout? Leggi solo questo file.`
2. Annota cosa trova: quali "bug" segnala? Sono davvero bug o miglioramenti generici (validazione dell'input, `round`, nomi delle variabili)?
3. Chiedi: `correggi i bug che hai trovato in @ex3_royalties.py`. Leggi il diff e approvalo.
4. Verifica tu con i test dell'amministrazione: `!python3 test_royalties.py ex3`. Quanti `FAIL` restano?
5. Chiedi: `di cosa avresti bisogno per essere sicuro che la funzione sia corretta?`

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** senza sapere cosa *dovrebbe* fare la funzione, Claude può solo controllare che il codice sia coerente con se stesso: le sue correzioni non fanno passare i test. Tieni gli appunti: nell'esercizio successivo (`ex4.md`) lo stesso codice arriva **insieme alle regole di business**, e il confronto è il punto dell'esercitazione.
