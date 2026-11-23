// Formattazione per l'interfaccia web.
export function prezzo(valore) {
  return new Intl.NumberFormat('it-IT', { style: 'currency', currency: 'EUR' }).format(valore);
}

export function riepilogoCarrello(righe) {
  return righe.map(r => `${r.quantita} × ${r.nome}`).join('\n');
}
