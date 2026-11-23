// Gestione degli ordini dell'API.
import { trovaProdotto, disponibile } from './prodotti.js';

export function validaOrdine(righe) {
  const errori = [];
  if (!Array.isArray(righe) || righe.length === 0) errori.push('ordine vuoto');
  for (const r of righe ?? []) {
    if (!Number.isInteger(r.quantita) || r.quantita <= 0) {
      errori.push(`quantità non valida per il prodotto ${r.id}`);
      continue;
    }
    if (!trovaProdotto(r.id)) errori.push(`prodotto ${r.id} inesistente`);
    else if (!disponibile(r.id, r.quantita)) errori.push(`prodotto ${r.id} non disponibile`);
  }
  return errori;
}

export function totaleOrdine(righe) {
  return righe.reduce((s, r) => s + trovaProdotto(r.id).prezzo * r.quantita, 0);
}

export function speseSpedizione(totale) {
  return totale >= 50 ? 0 : 4.9;
}
