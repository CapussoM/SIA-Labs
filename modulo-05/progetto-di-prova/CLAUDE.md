# CLAUDE.md · Monorepo negozio

<!-- Questo file è volutamente troppo lungo: è il materiale del Lab 2 del modulo 5. -->

## Panoramica
Questo è il monorepo del negozio online. Contiene l'API degli ordini, l'interfaccia web e alcuni script.
Il progetto è nato nel 2023 come prototipo ed è cresciuto molto da allora. Cerca sempre di scrivere codice di qualità.
Formatta il codice in modo corretto e mantieni i file organizzati.

## Comandi
- Installa le dipendenze con `yarn install`
- Esegui tutti i test con `npm test`
- Test solo dell'API: `npm run test:api`
- Test solo del web: `npm run test:web`
- Prima di ogni commit esegui i test.

## Struttura del repository
- `packages/`
- `packages/api/`
- `packages/api/src/`
- `packages/api/src/ordini.js`
- `packages/api/src/prodotti.js`
- `packages/api/tests/`
- `packages/api/tests/ordini.test.js`
- `packages/web/`
- `packages/web/src/`
- `packages/web/src/formatta.js`
- `packages/web/tests/`
- `packages/web/tests/formatta.test.js`
- `logs/`
- `logs/app.log`
- `docs/`
- `docs/architettura.md`
- `scripts/`
- `package.json`
- `CLAUDE.md`

## Stile del codice
- Indentazione a 2 spazi.
- Usa sempre `const`, `let` solo se la variabile cambia.
- Nomi di funzioni e variabili in italiano, in camelCase.
- Niente `var`.
- Indentazione a 4 spazi nei file dell'API.
- Preferisci funzioni piccole e pure.

## Convenzioni dell'API (packages/api)
- Ogni funzione pubblica valida i propri input e restituisce un array di errori, mai eccezioni.
- I messaggi di errore sono in italiano, minuscoli, senza punto finale.
- Gli importi sono numeri in euro, arrotondati a due decimali solo nella risposta HTTP.
- Ogni nuovo endpoint ha almeno un test di successo e uno di errore.
- Le funzioni che leggono il catalogo passano da `trovaProdotto`, mai accesso diretto a `PRODOTTI`.
- Le spese di spedizione sono calcolate solo in `speseSpedizione`.
- Non loggare mai dati personali dei clienti.
- I codici HTTP: 201 per creazione, 422 per errori di validazione, 404 per risorse mancanti.

## Convenzioni del web (packages/web)
- Le funzioni di formattazione non fanno chiamate di rete.
- I prezzi si formattano sempre con `prezzo()` in `formatta.js`.
- Il simbolo di moltiplicazione nei riepiloghi è ×, non x.
- Ogni componente nuovo ha un test di formattazione.

## Procedura di rilascio
1. Assicurati di essere su `main` e di aver fatto pull.
2. Esegui `npm test` e verifica che passi tutto.
3. Aggiorna la versione in `package.json` seguendo semver.
4. Aggiorna `docs/CHANGELOG.md` con le modifiche dall'ultimo tag.
5. Crea un commit `release: vX.Y.Z`.
6. Crea il tag `vX.Y.Z`.
7. Fai push di commit e tag.
8. Apri la pagina delle release su GitHub e incolla il changelog.
9. Avvisa il canale #negozio-rilasci.
10. Controlla i log di produzione per 30 minuti.
11. Se compaiono errori nuovi, segui la procedura di rollback.
12. Rollback: crea un tag dalla versione precedente e rilancia il deploy.
13. Aggiorna la pagina di stato.
14. Scrivi una nota nel documento di post-mortem se c'è stato un rollback.

## Procedura di migrazione del database
1. Crea un file in `scripts/migrazioni/` con nome `AAAAMMGG_descrizione.sql`.
2. Scrivi sempre anche la migrazione inversa.
3. Prova la migrazione su una copia del database di sviluppo.
4. Misura il tempo di esecuzione sulla copia.
5. Se dura più di un minuto, pianificala fuori orario.
6. Chiedi una revisione a un collega del team dati.
7. Esegui la migrazione in staging.
8. Verifica le query più frequenti in staging.
9. Esegui la migrazione in produzione.
10. Annota l'esito nel registro delle migrazioni.

## Sicurezza
- Non modificare MAI il file `.env`. Non leggerlo e non stamparne il contenuto.
- Non fare mai `git push --force`.

## Dipendenze
- node 20 o successivo
- nessuna dipendenza di runtime
- node:test per i test
- node:assert per le asserzioni
- Intl per la formattazione dei prezzi

## Storia del progetto
- gennaio 2023: aggiunto il catalogo prodotti
- febbraio 2023: rifatto il calcolo del totale
- marzo 2023: introdotti i test con node:test
- aprile 2023: spostata la formattazione nel pacchetto web
- maggio 2023: corretto un bug nelle spese di spedizione
- giugno 2023: aggiunta la validazione degli ordini
- luglio 2023: migrato da Jest a node:test
- agosto 2023: rinominate le funzioni in italiano
- settembre 2023: aggiunto il log delle richieste
- ottobre 2023: ottimizzata la cache dei prodotti
- novembre 2023: aggiunto il catalogo prodotti
- dicembre 2023: rifatto il calcolo del totale
- gennaio 2024: introdotti i test con node:test
- febbraio 2024: spostata la formattazione nel pacchetto web
- marzo 2024: corretto un bug nelle spese di spedizione
- aprile 2024: aggiunta la validazione degli ordini
- maggio 2024: migrato da Jest a node:test
- giugno 2024: rinominate le funzioni in italiano
- luglio 2024: aggiunto il log delle richieste
- agosto 2024: ottimizzata la cache dei prodotti
- settembre 2024: aggiunto il catalogo prodotti
- ottobre 2024: rifatto il calcolo del totale
- novembre 2024: introdotti i test con node:test
- dicembre 2024: spostata la formattazione nel pacchetto web
- gennaio 2025: corretto un bug nelle spese di spedizione
- febbraio 2025: aggiunta la validazione degli ordini
- marzo 2025: migrato da Jest a node:test
- aprile 2025: rinominate le funzioni in italiano
- maggio 2025: aggiunto il log delle richieste
- giugno 2025: ottimizzata la cache dei prodotti
- luglio 2025: aggiunto il catalogo prodotti
- agosto 2025: rifatto il calcolo del totale
- settembre 2025: introdotti i test con node:test
- ottobre 2025: spostata la formattazione nel pacchetto web
- novembre 2025: corretto un bug nelle spese di spedizione
- dicembre 2025: aggiunta la validazione degli ordini

## Note personali di Marco
- Il mio ambiente di staging è http://localhost:4000
- Uso i dati di prova in `~/dati-negozio-marco/`
- Preferisco risposte brevi

## Glossario
- **ordine**: insieme di righe con prodotto e quantità
- **riga**: un prodotto con la sua quantità
- **catalogo**: elenco dei prodotti in vendita
- **spedizione gratuita**: sopra la soglia di 50 euro

## Esempi di codice da seguire

```js
// Esempio di funzione di validazione
export function validaQualcosa(input) {
  const errori = [];
  if (!input) errori.push('input mancante');
  return errori;
}

// Esempio di test
test('validazione di un input vuoto', () => {
  assert.deepEqual(validaQualcosa(null), ['input mancante']);
});

// Esempio di formattazione
export function etichetta(prodotto) {
  return `${prodotto.nome} (${prezzo(prodotto.prezzo)})`;
}
```

## Domande frequenti
**Dove si trova il catalogo?**
In packages/api/src/prodotti.js.

**Come si calcola il totale?**
Con totaleOrdine in packages/api/src/ordini.js.

**Dove sono i test?**
In packages/*/tests/.

**Che test runner usiamo?**
node:test, integrato in Node.

**Dove sono i log?**
In logs/app.log.

**Come si formatta un prezzo?**
Con prezzo() in packages/web/src/formatta.js.

**Chi revisiona le migrazioni?**
Un collega del team dati.

**Dove si annotano i rilasci?**
In docs/CHANGELOG.md.

**Che versione di Node serve?**
La 20 o successiva.

**Si possono aggiungere dipendenze?**
Solo dopo averne parlato con il team.

**Come si chiamano le funzioni?**
In italiano, camelCase.

**Che indentazione usiamo?**
Vedi la sezione Stile del codice.

## Storia del progetto (2026)
- gennaio 2026: aggiornato Node alla 20
- febbraio 2026: aggiunti test per il web
- marzo 2026: rifatta la pagina del carrello
- aprile 2026: introdotto il glossario
- maggio 2026: corretto un refuso nei messaggi di errore
- giugno 2026: ottimizzato il log
- luglio 2026: aggiornato Node alla 20
- agosto 2026: aggiunti test per il web
- settembre 2026: rifatta la pagina del carrello
- ottobre 2026: introdotto il glossario
- novembre 2026: corretto un refuso nei messaggi di errore
