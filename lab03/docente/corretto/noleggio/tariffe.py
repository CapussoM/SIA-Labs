"""Tariffe di noleggio di BiciCittà.

Tutti gli importi sono in centesimi di euro (100 = 1,00 €).
"""

TARIFFA_BLOCCO = {"bici": 100, "ebike": 200}   # centesimi per blocco di 30 minuti
TETTO = {"bici": 1200, "ebike": 2500}           # costo massimo di un noleggio
MINUTI_BLOCCO = 30
MINUTI_GRATIS_ABBONATI = 15
MAGGIORAZIONE_WEEKEND = 20                       # percentuale


def costo_noleggio(minuti, mezzo, giorno, abbonato):
    """Calcola il costo di un noleggio, in centesimi.

    Parametri
      minuti    durata del noleggio in minuti interi (0 o più)
      mezzo     "bici" oppure "ebike"
      giorno    giorno della settimana: 1 = lunedì, 2 = martedì, ...,
                5 = venerdì, 6 = sabato, 7 = domenica
      abbonato  True se il cliente ha un abbonamento attivo

    Regole di business
      R1  Si paga a blocchi di 30 minuti: 1,00 € a blocco per la bici,
          2,00 € a blocco per la ebike. Ogni blocco iniziato si paga intero:
          31 minuti sono 2 blocchi, 45 minuti sono 2 blocchi.
      R2  Gli abbonati non pagano i primi 15 minuti di ogni noleggio.
          Un noleggio di 15 minuti o meno è gratuito; oltre, i blocchi si
          contano sulla durata meno 15 minuti (40 minuti -> 25 -> 1 blocco).
      R3  Il sabato e la domenica il costo aumenta del 20%.
      R4  La maggiorazione del weekend non si applica agli abbonati.
      R5  Un singolo noleggio non costa mai più del tetto: 12,00 € per la
          bici, 25,00 € per la ebike. Il tetto vale sul costo finale,
          maggiorazione del weekend compresa.
      R6  Un mezzo diverso da "bici" ed "ebike" è un errore (ValueError).
    """
    if mezzo not in TARIFFA_BLOCCO:
        raise ValueError("mezzo sconosciuto: " + str(mezzo))

    if abbonato:
        if minuti <= MINUTI_GRATIS_ABBONATI:
            return 0
        minuti = minuti - MINUTI_GRATIS_ABBONATI

    # numero di blocchi, contando anche quello iniziato
    blocchi = minuti // MINUTI_BLOCCO
    if minuti % MINUTI_BLOCCO > 0:
        blocchi = blocchi + 1

    costo = blocchi * TARIFFA_BLOCCO[mezzo]

    # maggiorazione del weekend
    if (giorno == 6 or giorno == 7) and not abbonato:
        costo = costo + costo * MAGGIORAZIONE_WEEKEND // 100

    # tetto per singolo noleggio
    if costo > TETTO[mezzo]:
        costo = TETTO[mezzo]

    return costo
