"""Fasce orarie del servizio BiciCittà."""


def fascia_oraria(orario):
    """Restituisce la fascia oraria di un orario: "notte", "giorno" o "sera".

    Parametri
      orario  un orario come testo, nel formato "HH:MM" (per esempio "07:30")

    Regole di business
      R1  Notte: dalle 00:00 alle 05:59 compresi.
      R2  Giorno: dalle 06:00 alle 19:59 compresi.
      R3  Sera: dalle 20:00 alle 23:59 compresi.
      R4  Il formato è esattamente "HH:MM": due cifre, i due punti, due
          cifre. Ore da 00 a 23, minuti da 00 a 59.
      R5  Qualsiasi altro testo è un errore (ValueError), per esempio
          "7:30" con una sola cifra per le ore.
    """
    if len(orario) != 5 or orario[2] != ":":
        raise ValueError("formato non valido: " + orario)

    testo_ore = orario[0:2]
    testo_minuti = orario[3:5]
    if not testo_ore.isdigit() or not testo_minuti.isdigit():
        raise ValueError("formato non valido: " + orario)

    ore = int(testo_ore)
    minuti = int(testo_minuti)
    if ore > 23 or minuti > 59:
        raise ValueError("orario inesistente: " + orario)

    if ore < 6:
        return "notte"
    if ore <= 20:
        return "giorno"
    return "sera"
