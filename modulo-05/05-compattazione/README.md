# Lab 5 · Cosa si perde in una compattazione

**Obiettivo:** verificare che un'istruzione data solo in chat può sparire dopo una compattazione, mentre una scritta in `CLAUDE.md` resta.

## Prima prova: istruzione solo in chat

1. `da ora, ogni messaggio di commit deve iniziare con [negozio]`
2. `correggi il bug in speseSpedizione e fai passare i test`
3. `/compact concentrati solo sui test`
4. `proponi il messaggio di commit per questa modifica`

Il messaggio inizia con `[negozio]`? Il risultato **non è garantito** in nessuno dei due sensi: dipende da cosa finisce nel riassunto. Proprio questa incertezza è il punto.

## Seconda prova: istruzione in CLAUDE.md

Ripristina il file (`git checkout packages/api`), aggiungi a `CLAUDE.md` una delle due varianti e ripeti in una **sessione nuova**.

Variante A, la convenzione direttamente:

```markdown
## Commit
- Ogni messaggio di commit inizia con [negozio]
```

Variante B, istruzioni per la compattazione:

```markdown
## Compact instructions
Quando compatti, conserva sempre: le convenzioni sui commit,
i test falliti con il loro motivo, i file modificati.
```

Il CLAUDE.md di progetto viene riletto dal disco dopo ogni compattazione, quindi la variante A sopravvive sempre.

## Il bug

`speseSpedizione` usa la soglia 500 invece di 50. Correzione: `return totale >= 50 ? 0 : 4.9;`. Dopo la correzione `npm test` passa tutti e 29 i test.
