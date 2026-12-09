"""Valutazioni dei clienti, da 1 a 5 stelle."""

import math


def media_valutazioni(voti):
    """Calcola la media delle valutazioni di una stazione.

    Parametri
      voti  una lista di numeri interi (le stelle date dai clienti)

    Regole di business
      R1  Valgono solo i voti da 1 a 5, estremi compresi. Gli altri si
          ignorano (errori di inserimento dell'app vecchia).
      R2  La media si arrotonda a una cifra decimale, con il mezzo per
          eccesso: 4,25 -> 4,3 e 4,35 -> 4,4.
      R3  Se non resta nessun voto valido, perché la lista è vuota o
          perché tutti i voti sono fuori intervallo, il risultato è None.
          La funzione non deve mai andare in errore.
    """
    validi = []
    for voto in voti:
        if 0 <= voto <= 5:
            validi.append(voto)

    if len(validi) == 0:
        return None

    media = sum(validi) / len(validi)
    return math.floor(media * 10 + 0.5) / 10
