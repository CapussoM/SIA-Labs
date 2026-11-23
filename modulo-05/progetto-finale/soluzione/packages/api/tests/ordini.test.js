import { test } from 'node:test';
import assert from 'node:assert/strict';
import { validaOrdine, totaleOrdine, speseSpedizione } from '../src/ordini.js';

test('ordine valido: prodotto 1, quantità 1', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 1 }]), []); });
test('ordine valido: prodotto 1, quantità 2', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 2 }]), []); });
test('ordine valido: prodotto 1, quantità 3', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 3 }]), []); });
test('ordine valido: prodotto 1, quantità 4', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 4 }]), []); });
test('ordine valido: prodotto 1, quantità 5', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 5 }]), []); });
test('ordine valido: prodotto 1, quantità 6', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 6 }]), []); });
test('ordine valido: prodotto 1, quantità 7', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 7 }]), []); });
test('ordine valido: prodotto 1, quantità 8', () => { assert.deepEqual(validaOrdine([{ id: 1, quantita: 8 }]), []); });
test('ordine valido: prodotto 2, quantità 1', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 1 }]), []); });
test('ordine valido: prodotto 2, quantità 2', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 2 }]), []); });
test('ordine valido: prodotto 2, quantità 3', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 3 }]), []); });
test('ordine valido: prodotto 2, quantità 4', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 4 }]), []); });
test('ordine valido: prodotto 2, quantità 5', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 5 }]), []); });
test('ordine valido: prodotto 2, quantità 6', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 6 }]), []); });
test('ordine valido: prodotto 2, quantità 7', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 7 }]), []); });
test('ordine valido: prodotto 2, quantità 8', () => { assert.deepEqual(validaOrdine([{ id: 2, quantita: 8 }]), []); });
test('ordine valido: prodotto 3, quantità 1', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 1 }]), []); });
test('ordine valido: prodotto 3, quantità 2', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 2 }]), []); });
test('ordine valido: prodotto 3, quantità 3', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 3 }]), []); });
test('ordine valido: prodotto 3, quantità 4', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 4 }]), []); });
test('ordine valido: prodotto 3, quantità 5', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 5 }]), []); });
test('ordine valido: prodotto 3, quantità 6', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 6 }]), []); });
test('ordine valido: prodotto 3, quantità 7', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 7 }]), []); });
test('ordine valido: prodotto 3, quantità 8', () => { assert.deepEqual(validaOrdine([{ id: 3, quantita: 8 }]), []); });
test('ordine vuoto rifiutato', () => { assert.deepEqual(validaOrdine([]), ['ordine vuoto']); });
test('prodotto esaurito rifiutato', () => { assert.equal(validaOrdine([{ id: 4, quantita: 1 }]).length, 1); });
test('totale di due righe', () => { assert.equal(totaleOrdine([{ id: 1, quantita: 2 }, { id: 2, quantita: 1 }]), 9); });
test('spedizione gratuita da 50 euro', () => { assert.equal(speseSpedizione(60), 0); });

test('quantità non intera rifiutata', () => {
  assert.deepEqual(validaOrdine([{ id: 1, quantita: 1.5 }]), ['quantità non valida per il prodotto 1']);
});
