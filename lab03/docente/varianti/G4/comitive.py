"""Prezzi per le comitive (scuole, gruppi, aziende).

Tutti gli importi sono in centesimi di euro (100 = 1,00 €).
"""

MIN_PERSONE = 1
MAX_PERSONE = 30


def prezzo_comitiva(persone, prezzo_unitario):
    """Calcola il prezzo totale di una prenotazione di gruppo, in centesimi.

    Parametri
      persone          numero di persone nel gruppo
      prezzo_unitario  prezzo del noleggio per una persona, in centesimi

    Regole di business
      R1  Il prezzo base è persone x prezzo unitario.
      R2  Da 5 a 9 persone, estremi compresi, si applica uno sconto del 10%.
      R3  Da 10 persone in su lo sconto è del 20%.
      R4  Una prenotazione va da 1 a 30 persone, estremi compresi.
          Fuori da questo intervallo è un errore (ValueError).
      R5  Lo sconto si calcola sul prezzo base e si arrotonda per difetto
          al centesimo.
    """
    if persone < MIN_PERSONE or persone >= MAX_PERSONE:
        raise ValueError("numero di persone non ammesso: " + str(persone))

    base = persone * prezzo_unitario

    if persone >= 10:
        percentuale = 20
    elif persone >= 5:
        percentuale = 10
    else:
        percentuale = 0

    sconto = base * percentuale // 100
    return base - sconto
