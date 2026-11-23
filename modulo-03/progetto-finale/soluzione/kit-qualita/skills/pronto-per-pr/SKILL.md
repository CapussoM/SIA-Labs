---
name: pronto-per-pr
description: Controlla che il branch corrente sia pronto per una pull request
disable-model-invocation: true
---

## Modifiche rispetto a main

!`git diff main...HEAD --stat`

!`git diff main...HEAD`

## Compito

1. Esegui i test del progetto (per questo progetto: `npm test`) e riporta l'esito.
2. Affida la revisione del diff al subagent revisore-sicurezza e attendi il suo risultato.
3. Restituisci un riepilogo con:
   - esito dei test
   - problemi critici trovati dal revisore
   - una bozza di titolo e descrizione per la pull request
4. Se ci sono test che falliscono o problemi critici, scrivi chiaramente che il branch **non** è pronto.
