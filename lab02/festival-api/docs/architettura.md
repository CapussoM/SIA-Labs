# Architettura

## Panoramica

Festival API è una libreria Python senza dipendenze esterne. Viene importata dal sito di vendita (progetto separato `festival-web`) e dal gestionale dell'assistenza clienti (`festival-desk`). Non espone direttamente endpoint HTTP: lo fanno i due progetti che la usano.

```text
festival-web ─┐
              ├──► festival (questa libreria) ──► nessuno stato: tutto in input/output
festival-desk ┘
```

La libreria è **senza stato**: ogni funzione riceve in input tutto quello che serve (ordine, cliente, date) e restituisce un dizionario. Non legge database, file o variabili d'ambiente. Questo rende i calcoli ripetibili e facili da testare.

## Moduli

### `festival.prezzi`
Calcola il prezzo di un ordine. Un ordine contiene biglietti tutti uguali (stesso settore, stessa giornata, stessa fascia d'età): il sito crea un ordine separato per ogni combinazione. Restituisce prezzo unitario, numero di biglietti paganti, commissioni e totale, oppure un codice di errore.

### `festival.rimborsi`
Calcola quanto restituire a un cliente che chiede un rimborso. Lo usa solo `festival-desk`: le richieste di rimborso passano sempre da un operatore.

### `festival.fedelta`
Calcola i punti del programma fedeltà per un ordine e il nuovo livello del cliente. I punti accumulati negli ultimi 12 mesi arrivano da `festival-desk`, che li legge dal CRM.

### `festival.ordini`
Collega prezzi e fedeltà: calcola il prezzo dell'ordine, poi i punti sull'importo pagato per i biglietti.

### Moduli di supporto
- `festival.calendario`: date delle giornate, giorni mancanti, apertura vendite.
- `festival.catalogo`: line-up e informazioni sui settori, usate dal sito per le pagine informative.
- `festival.report`: riepiloghi per l'ufficio commerciale.
- `festival.importi`: conversione e arrotondamento degli importi.

## Flusso di un ordine

1. Il cliente sceglie settore, giornata e quantità sul sito.
2. `festival-web` chiama `elabora_ordine` con i dati dell'ordine e del cliente.
3. Il sito mostra il riepilogo (prezzo unitario, commissioni, totale) e i punti che il cliente guadagnerà.
4. Dopo il pagamento, `festival-desk` registra i punti nel CRM.

## Dove sono le regole di business

Le regole (prezzi, sconti, rimborsi, punti) sono decise dall'ufficio commerciale, dal legale e dal marketing, non dagli sviluppatori. Le trovi nei documenti in `docs/`: il codice deve rispecchiarle. In caso di dubbio chiedi al referente del comitato indicato nei verbali.

## Decisioni tecniche

- **Decimal per gli importi**: mai `float` nei calcoli di denaro. Vedi [guida-sviluppo.md](guida-sviluppo.md).
- **Errori come valori**: le funzioni non sollevano eccezioni per errori di business (settore inesistente, termine scaduto...), ma restituiscono un campo `errore` con un codice in maiuscolo. Le eccezioni sono riservate agli errori di programmazione.
- **Nessuna dipendenza esterna**: la libreria deve poter girare anche sui terminali delle casse del festival, che hanno solo la libreria standard di Python.
