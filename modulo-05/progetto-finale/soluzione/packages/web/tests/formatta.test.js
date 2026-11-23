import { test } from 'node:test';
import assert from 'node:assert/strict';
import { riepilogoCarrello } from '../src/formatta.js';

test('riepilogo di due righe', () => { assert.equal(riepilogoCarrello([{ quantita: 2, nome: 'Penna' }, { quantita: 1, nome: 'Zaino' }]), '2 × Penna\n1 × Zaino'); });
