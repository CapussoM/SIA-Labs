"""Punti del programma fedeltà BiciCittà Club."""

MOLTIPLICATORE = {"base": 1.0, "argento": 1.5, "oro": 2.0}
BONUS_PRIMO_NOLEGGIO = 10


def punti_guadagnati(spesa, livello, primo_del_mese):
    """Calcola i punti fedeltà guadagnati con un noleggio.

    Parametri
      spesa           importo pagato per il noleggio, in centesimi
      livello         "base", "argento" oppure "oro"
      primo_del_mese  True se è il primo noleggio del cliente nel mese

    Regole di business
      R1  Si guadagna 1 punto per ogni euro intero speso; i centesimi
          non contano (spesa di 7,90 € -> 7 punti).
      R2  I punti di R1 si moltiplicano per il livello del cliente:
          base x1, argento x1,5, oro x2. Il risultato si arrotonda per
          difetto (7 punti x 1,5 = 10,5 -> 10).
      R3  Il primo noleggio del mese dà 10 punti di bonus.
          Il bonus si aggiunge DOPO il moltiplicatore: non si moltiplica.
      R4  Un noleggio gratuito (spesa 0) non dà punti, e nemmeno il bonus
          del primo noleggio del mese.
      R5  Un livello diverso da quelli elencati è un errore (ValueError).
    """
    if livello not in MOLTIPLICATORE:
        raise ValueError("livello sconosciuto: " + str(livello))

    if spesa <= 0:
        return 0

    punti = spesa // 100
    punti = int(punti * MOLTIPLICATORE[livello])

    if primo_del_mese:
        punti = punti + BONUS_PRIMO_NOLEGGIO

    return punti
