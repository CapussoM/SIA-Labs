---
name: convenzioni-test
description: Convenzioni per scrivere e modificare i test di questo progetto
paths:
  - "**/*.test.*"
  - "tests/**"
---

Quando scrivi o modifichi un test:

- Un comportamento per test, con un nome che dice cosa ci si aspetta
- Usa `node:test` e `node:assert/strict`, come i test esistenti
- Niente rete né orologio reale: usa dei mock
- Ogni bug corretto porta con sé il test che lo riproduce
- Esegui `npm test` alla fine e riporta l'esito
