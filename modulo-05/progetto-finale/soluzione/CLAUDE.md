# Monorepo negozio

Negozio online: API degli ordini (`packages/api`) e formattazione per il web (`packages/web`). Node.js 20+, nessuna dipendenza di runtime.

## Comandi

- Tutti i test: `npm test` (reporter TAP di node:test)
- Solo API: `npm run test:api` · solo web: `npm run test:web`
- Esegui i test prima di ogni commit
- Non serve installare nulla: niente `npm install`

## Stile

- Indentazione a 2 spazi in tutto il repository
- `const` di default, `let` solo se la variabile cambia, mai `var`
- Nomi di funzioni e variabili in italiano, camelCase
- Funzioni piccole e pure dove possibile
- Nessuna nuova dipendenza senza averne parlato con il team

## Dominio

- Spedizione gratuita da 50 euro in su (`speseSpedizione`)
- Un ordine è un array di righe `{ id, quantita }`

## Dove trovare il resto

- Convenzioni dell'API: `.claude/rules/api.md`, si caricano quando lavori in `packages/api`
- Convenzioni del web: `packages/web/CLAUDE.md`
- Rilascio e migrazioni del database: skill `/rilascio` e `/migrazione-db`
- Architettura: `docs/architettura.md`
- Log dell'applicazione: `logs/app.log` (grande: cercaci dentro con grep, non leggerlo tutto)

## Compact instructions

Quando compatti, conserva: test falliti e il loro motivo, file modificati, decisioni prese sulle convenzioni.
