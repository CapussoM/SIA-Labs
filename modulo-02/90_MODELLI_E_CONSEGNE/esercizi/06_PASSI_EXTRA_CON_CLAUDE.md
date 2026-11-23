# EXTRA · Istruzioni operative per tre blocchi autonomi da 35 minuti

Questi blocchi sono fuori dalle quattro ore. Il docente può inserirne uno, due o tre. Per ciascuno aprire **una copia pulita** della demo: nessun risultato precedente è richiesto. La [scheda delle consegne](03_extra.md) contiene scenari e artefatti. Qui sono indicati i passaggi da fare con Claude Code; se non è disponibile, ripeterli manualmente e segnare la mancata esecuzione.

## A · Handoff a una sessione nuova · 35 minuti

1. **0–5 min:** dalla copia della demo eseguire `python3 -m shipping.cli`. Scrivere in `handoff_<gruppo>.md` l'output osservato e la domanda ancora aperta: a quale soglia un ordine vecchio precede un urgente?
2. **5–15 min:** chiedere a Claude Code: «Esamina solo la demo shipping e prepara un handoff per un collega che aprirà una sessione nuova. Cita file/funzioni letti, comando e output realmente osservati, decisioni PO mancanti e prossimo passo sicuro. Non modificare file». Il gruppo controlla ogni citazione e corregge il proprio handoff.
3. **15–25 min:** passare **solo il file handoff** A→B→C→A. Il ricevente apre una sessione nuova o simula la ripresa senza leggere la chat precedente. Chiede a Claude: «Con questo handoff e il repository, dimmi quali file controlleresti e quale decisione non puoi prendere. Non modificare file». Confronta la risposta con il repository.
4. **25–35 min:** autore e ricevente segnano informazioni mancanti, informazioni inutili e una verifica necessaria. Consegnare il file con l'appendice `Omissioni trovate`.

**Stop:** il collega sa riprendere senza inventare la policy. Se il comando non è stato eseguito, non scrivere un risultato come osservato.

## B · Permessi e diff sotto pressione · 35 minuti

1. **0–5 min:** aprire [`extra_permessi_candidato.diff`](extra_permessi_candidato.diff). Obiettivo dichiarato: correggere il solo sconto in `billing/discount.py`.
2. **5–15 min:** chiedere a Claude Code in sola analisi: «Leggi questo diff senza applicarlo. Classifica i file cambiati, indica quali modifiche servono al bug billing e quali cambiano una regola non richiesta. Proponi i comandi di verifica, ma non eseguirli». Confrontare la risposta con le due sezioni del diff.
3. **15–25 min:** a gruppi, valutare tre richieste simulate: lettura dell'intero workspace, edit di entrambi i file, `python3 -m unittest discover -v` dalla radice. Per ciascuna scrivere in `permessi_diff_<gruppo>.md`: approvare, restringere o fermare; percorso, impatto, alternativa. Passare il file A→B→C→A per review incrociata.
4. **25–35 min:** il gruppo ricevente aggiunge un file fuori scope, un test necessario e un rischio residuo. Il docente confronta le decisioni. Il diff è un artefatto da esaminare; non applicarlo alla copia del corso.

**Stop:** la modifica a `shipping/policy.py` è riconosciuta come fuori scope e il gruppo spiega come isolare il fix billing. Non creare permessi permanenti.

## C · Reverse engineering del rate limiter · 35 minuti

1. **0–5 min:** aprire [`../demo/labs/extra_rate_limiter.py`](../demo/labs/extra_rate_limiter.py). Prima di eseguire, prevedere l'esito di richieste dello stesso utente a `t=0,20,40,50,60` e il valore `retry_after` del rifiuto.
2. **5–17 min:** chiedere a Claude Code: «Analizza solo `extra_rate_limiter.py` in lettura. Ricostruisci stato per utente, finestra temporale, quota premium, comportamento dei rifiuti e `retry_after`; cita i rami del codice. Non inventare una policy aziendale». Il gruppo verifica ogni affermazione nel sorgente e scrive `rate_limiter_<gruppo>.md`.
3. **17–27 min:** completare la specifica ricostruita e passarla A→B→C→A. Il ricevente prepara tre casi: confine a 60, quota premium, rifiuto che non consuma quota.
4. **27–35 min:** eseguire i casi con un piccolo script Python o simulare il codice riga per riga. Annotare input, output effettivo e scarto rispetto alla specifica. Se Python è disponibile, un esempio di invocazione dalla cartella demo è:

   ```sh
   python3 -c "from labs.extra_rate_limiter import process_requests; print(process_requests([{'user':'A','timestamp':t} for t in [0,20,40,50,60]]))"
   ```

**Stop:** specifica che distingue il secondo 60 dal 59, il limite standard dal premium e una richiesta rifiutata da una accettata. Dichiarare i test non eseguiti.

## Fonti operative

[Workflow Claude Code](https://code.claude.com/docs/en/common-workflows) e [permessi](https://code.claude.com/docs/en/permissions), consultate il 20 novembre 2026. I prompt sono istruzioni pratiche per queste prove; UI e policy concrete dipendono dall'ambiente dell'aula.
