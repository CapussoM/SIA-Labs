// Catalogo prodotti dell'API.
export const PRODOTTI = [
  { id: 1, nome: 'Penna a sfera', prezzo: 2.0, disponibili: 120 },
  { id: 2, nome: 'Quaderno A4', prezzo: 5.0, disponibili: 45 },
  { id: 3, nome: 'Zaino da città', prezzo: 49.9, disponibili: 8 },
  { id: 4, nome: 'Borraccia termica', prezzo: 19.5, disponibili: 0 }
];

export function trovaProdotto(id) {
  return PRODOTTI.find(p => p.id === id) ?? null;
}

export function disponibile(id, quantita) {
  const p = trovaProdotto(id);
  return p !== null && p.disponibili >= quantita;
}
