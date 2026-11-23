// Carrello della spesa di un piccolo negozio online.
import { config } from './config.js';

export function creaCarrello() {
  return { righe: [] };
}

export function aggiungi(carrello, prodotto, quantita = 1) {
  // TODO: rifiutare quantità negative o non intere
  const riga = carrello.righe.find(r => r.prodotto.id === prodotto.id);
  if (riga) {
    riga.quantita += quantita;
  } else {
    carrello.righe.push({ prodotto, quantita });
  }
  return carrello;
}

export function rimuovi(carrello, idProdotto) {
  carrello.righe = carrello.righe.filter(r => r.prodotto.id !== idProdotto);
  return carrello;
}

export function subtotale(carrello) {
  return carrello.righe.reduce((somma, r) => somma + r.prodotto.prezzo * r.quantita, 0);
}

export function applicaSconto(totale, percentuale) {
  // BUG voluto per il Lab 6: lo sconto dovrebbe essere percentuale / 100
  return totale - totale * percentuale;
}

export function totale(carrello, codiceSconto) {
  let t = subtotale(carrello);
  if (codiceSconto && config.sconti[codiceSconto]) {
    t = applicaSconto(t, config.sconti[codiceSconto]);
  }
  // TODO: aggiungere le spese di spedizione sotto la soglia di config.sogliaSpedizioneGratis
  return Math.round(t * 100) / 100;
}
