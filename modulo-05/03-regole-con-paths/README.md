# Lab 3 · Regole che si accendono da sole

**Obiettivo:** spostare le convenzioni dell'API in una regola con `paths` e quelle del web in un `CLAUDE.md` annidato, poi verificare **quando** si caricano.

## Passi

1. Crea i due file (puoi copiarli da `soluzione/`):

   ```bash
   mkdir -p .claude/rules
   cp "[SIA Labs]/modulo-05/03-regole-con-paths/soluzione/.claude/rules/api.md" .claude/rules/
   cp "[SIA Labs]/modulo-05/03-regole-con-paths/soluzione/packages/web/CLAUDE.md" packages/web/
   ```

   Togli dal `CLAUDE.md` principale le due sezioni di convenzioni, altrimenti si caricano comunque.

2. Sessione nuova: `claude`, poi `/context`. La regola API **non** deve comparire.
3. Chiedi: `in validaOrdine rifiuta le quantità non intere`, poi `/context`. Ora la regola compare.
4. Controlla il risultato: `git diff packages/api`.

## Cosa controllare nel diff

- Il messaggio di errore è in italiano, minuscolo, senza punto finale (es. `quantità non valida per il prodotto 1`)
- `validaOrdine` aggiunge l'errore all'array, **non** lancia un'eccezione
- C'è almeno un test nuovo per il caso di errore

## Variante

Chiedi una modifica a `packages/web/src/formatta.js` (per esempio una funzione `etichetta(prodotto)`) e verifica con `/memory` o `/context` che `packages/web/CLAUDE.md` venga caricato.

## Domanda per il gruppo

Regola con `paths` o `CLAUDE.md` nella sottocartella? Funzionano entrambi. Le regole stanno tutte in un posto e possono puntare a file sparsi (`**/*.test.js`); i CLAUDE.md annidati stanno vicino al codice che descrivono.
