# Extra A · Una skill che si attiva solo sui test

Da fare dopo il blocco 01 (skill).

**Obiettivo:** usare il campo `paths` perché la skill venga caricata in automatico solo quando Claude lavora su file di test.

## Passi

1. Copia `soluzione/convenzioni-test/` in `.claude/skills/`.
2. Confronta due richieste:
   ```text
   aggiungi un test per la funzione rimuovi in tests/carrello.test.js
   ```
   ```text
   migliora il README
   ```

## Cosa osservare

Lavorando sul test le convenzioni vengono applicate; sul README la skill resta ferma.

## Da sapere

- `paths` accetta una stringa separata da virgole o una lista YAML.
- I pattern sono relativi alla cartella in cui gira Claude: i file fuori non corrispondono.
- Domanda: che differenza c'è con una regola per percorso in `.claude/rules/`?
