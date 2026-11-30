# Caccia al bug con le regole

Stesso problema di `ex3.md`, stessa identica funzione. L'unica differenza: in `ex4_royalties.py` le **regole di business** dell'ufficio amministrazione sono scritte in cima al file, come blocco di commenti.

| File | Contenuto |
|---|---|
| `ex4_royalties.py` | Regole di business + la stessa `calculate_monthly_payout` di `ex3_royalties.py` |
| `test_royalties.py` | Le regole tradotte in `assert`, gli stessi usati in `ex3.md`: `python3 test_royalties.py ex4` |

Avvia Claude Code con `claude` nella cartella `01_Understand/` (oppure `/clear` se arrivi da `ex3.md`: deve partire da un contesto pulito).

1. Chiedi:
   `@ex4_royalties.py alcuni artisti ricevono pagamenti sbagliati. La funzione rispetta tutte le regole di business scritte in cima al file? Per ogni regola dimmi se è rispettata e, se no, in quale riga. Non modificare nulla.`
2. Confronta con gli appunti di `ex3.md`. Claude dovrebbe trovare **due** bug:
   - regola 1: `> MIN_DURATION` esclude gli ascolti di 30 secondi esatti, che invece contano;
   - regola 2: manca del tutto il controllo anti-frode sugli ascolti ripetuti dello stesso utente.
3. Esegui i test: `!python3 test_royalties.py ex4`. Due falliscono (`FAIL`), uno per ciascun bug.
4. Chiedi: `correggi i bug rispettando le regole e riesegui python3 test_royalties.py ex4`. Leggi il diff prima di approvarlo.
5. Confronto finale: `!python3 test_royalties.py` controlla entrambe le versioni. ex4 è tutto `OK`; ex3 di solito ha ancora almeno il `FAIL` della regola 2.

Quando hai finito, digita `/exit` per uscire da Claude Code.

**Cosa osservare:** il codice è lo stesso nei due esercizi: cambia solo il contesto. In `ex3` Claude poteva al massimo notare che `>` è "sospetto"; il bug della regola 2 era **invisibile**, perché non si può vedere una riga che manca senza sapere che dovrebbe esserci. Per questo conviene scrivere le regole dove Claude le può leggere (nel codice, in un documento o nel `CLAUDE.md`, vedi `03_ClaudeMD/`) e tradurle in test: un test è una regola che Claude può eseguire.
