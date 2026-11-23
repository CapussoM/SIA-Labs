// Configurazione del negozio. I segreti vanno in .env, mai qui.
export const config = {
  valuta: 'EUR',
  sogliaSpedizioneGratis: 50,
  speseSpedizione: 4.9,
  sconti: {
    BENVENUTO: 10,
    BLACKFRIDAY: 30
  }
};

// TODO: leggere la chiave del sistema di pagamento da process.env.PAGAMENTI_API_KEY
