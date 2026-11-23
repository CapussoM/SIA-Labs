// Formattazione dei prezzi per l'interfaccia.
export function formattaPrezzo(valore, valuta = 'EUR') {
  return new Intl.NumberFormat('it-IT', { style: 'currency', currency: valuta }).format(valore);
}

export function riepilogo(carrello) {
  // TODO: mostrare anche lo sconto applicato
  return carrello.righe
    .map(r => `${r.quantita} x ${r.prodotto.nome}`)
    .join('\n');
}
