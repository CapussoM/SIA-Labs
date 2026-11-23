---
paths:
  - "packages/api/**"
---

# Convenzioni dell'API

- Ogni funzione pubblica valida i propri input e restituisce un array di errori, mai eccezioni
- Messaggi di errore in italiano, minuscoli, senza punto finale (es. `quantità non valida`)
- Importi in euro come numeri; arrotonda a due decimali solo nella risposta HTTP
- Il catalogo si legge solo tramite `trovaProdotto`, mai accedendo a `PRODOTTI`
- Le spese di spedizione si calcolano solo in `speseSpedizione`
- Mai loggare dati personali dei clienti
- Codici HTTP: 201 creazione, 422 errori di validazione, 404 risorsa mancante
- Ogni nuova funzione o endpoint ha almeno un test di successo e uno di errore
