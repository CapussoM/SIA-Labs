# Lab 6 · Risorse e prompt del server negozio

**Obiettivo:** trovare nei menu le due risorse e il prompt che il server espone già, usarli e capire nel codice come vengono serviti.

## Passi

```text
@negozio:catalogo://sconti quali codici sono attivi e quanto valgono?
/mcp__negozio__scheda_prodotto 3
spiegami in server.js come funzionano resources/read e prompts/get
aggiungi la risorsa catalogo://esauriti
```

Scrivi `@` e `/` senza completare: le risorse compaiono accanto ai file, il prompt come `/negozio:scheda_prodotto (MCP)`.

## Cosa osservare

- La risorsa arriva come allegato senza che Claude chiami uno strumento.
- Il prompt diventa un comando con argomenti separati da spazi.

## Domanda

Quando conviene esporre un dato come risorsa invece che come strumento?
Risorsa: quando è la persona a decidere di allegarla. Strumento: quando deve essere Claude a decidere se e quando servono i dati, magari con parametri.
