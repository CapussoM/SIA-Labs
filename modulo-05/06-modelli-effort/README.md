# Lab 6 · Stesso compito, tre configurazioni

**Obiettivo:** confrontare qualità e consumo dello stesso compito con tre combinazioni di modello ed effort.

## Preparazione

Il progetto deve essere sotto git (vedi il README del modulo). Ogni prova parte da una sessione **nuova** e da file puliti.

## Le tre prove

```bash
claude --model haiku --effort low
claude --model sonnet
claude --model opus --effort high
```

In ognuna lo stesso prompt:

```
risolvi il TODO in validaOrdine e aggiungi un test
```

Prima di uscire: `/usage`. Dopo ogni prova: `git diff` per giudicare la qualità, poi `git checkout packages/api` per ripartire puliti.

Se il tuo piano non include opus, usa `--model sonnet --effort high` per la terza prova.

## Tabella

| Configurazione | Costo / consumo | Token | Test passano? | Qualità del codice (1-5) | Note |
|---|---|---|---|---|---|
| haiku · low | | | | | |
| sonnet · default | | | | | |
| opus · high | | | | | |

## Una soluzione corretta

```js
for (const r of righe ?? []) {
  if (!Number.isInteger(r.quantita) || r.quantita <= 0) {
    errori.push(`quantità non valida per il prodotto ${r.id}`);
    continue;
  }
  if (!trovaProdotto(r.id)) errori.push(`prodotto ${r.id} inesistente`);
  else if (!disponibile(r.id, r.quantita)) errori.push(`prodotto ${r.id} non disponibile`);
}
```

## Discussione

Per un compito così piccolo la configurazione più costosa non dà di solito un risultato migliore. Dove vale la pena pagare di più? Nella pianificazione di modifiche ampie: è l'idea dietro l'alias `opusplan`.
