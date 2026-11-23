import { test } from 'node:test';
import assert from 'node:assert/strict';
import { creaCarrello, aggiungi, rimuovi, subtotale, totale } from '../src/carrello.js';

const penna = { id: 1, nome: 'Penna', prezzo: 2 };
const quaderno = { id: 2, nome: 'Quaderno', prezzo: 5 };

test('aggiungere due volte lo stesso prodotto somma le quantità', () => {
  const c = aggiungi(aggiungi(creaCarrello(), penna), penna, 2);
  assert.equal(c.righe.length, 1);
  assert.equal(c.righe[0].quantita, 3);
});

test('rimuovere un prodotto lo toglie dal carrello', () => {
  const c = rimuovi(aggiungi(creaCarrello(), penna), penna.id);
  assert.equal(c.righe.length, 0);
});

test('il subtotale somma prezzo per quantità', () => {
  const c = aggiungi(aggiungi(creaCarrello(), penna, 3), quaderno);
  assert.equal(subtotale(c), 11);
});

// Questo test fallisce finché non si corregge applicaSconto (Lab 6).
test('il codice BENVENUTO applica il 10% di sconto', () => {
  const c = aggiungi(creaCarrello(), quaderno, 10);
  assert.equal(totale(c, 'BENVENUTO'), 45);
});
