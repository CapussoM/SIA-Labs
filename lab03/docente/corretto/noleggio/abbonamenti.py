"""Scadenza degli abbonamenti BiciCittà."""

from datetime import date

GIORNI_NEL_MESE = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def bisestile(anno):
    """True se l'anno è bisestile (calendario gregoriano)."""
    return (anno % 4 == 0 and anno % 100 != 0) or anno % 400 == 0


def giorni_nel_mese(anno, mese):
    """Numero di giorni del mese indicato (mese da 1 a 12)."""
    if mese == 2 and bisestile(anno):
        return 29
    return GIORNI_NEL_MESE[mese - 1]


def aggiungi_mesi(inizio, mesi):
    """Lo stesso giorno, il numero di mesi indicato dopo (da 1 a 11).

    Se quel giorno non esiste nel mese di arrivo, restituisce l'ultimo
    giorno di quel mese.
    """
    anno = inizio.year
    mese = inizio.month + mesi
    if mese > 12:
        mese = mese - 12
        anno = anno + 1
    giorno = inizio.day
    ultimo = giorni_nel_mese(anno, mese)
    if giorno > ultimo:
        giorno = ultimo
    return date(anno, mese, giorno)


def scadenza_abbonamento(inizio, tipo):
    """Calcola la data di scadenza di un abbonamento.

    L'abbonamento vale fino al giorno di scadenza compreso.

    Parametri
      inizio  data di inizio (datetime.date)
      tipo    "mensile", "trimestrale" oppure "annuale"

    Regole di business
      R1  Il mensile scade lo stesso giorno del mese successivo:
          10 marzo 2026 -> 10 aprile 2026; 15 dicembre 2026 -> 15 gennaio 2027.
      R2  Se quel giorno non esiste nel mese di scadenza, scade l'ultimo
          giorno di quel mese: 31 gennaio 2026 -> 28 febbraio 2026,
          31 gennaio 2028 -> 29 febbraio 2028 (il 2028 è bisestile).
      R3  Il trimestrale scade lo stesso giorno di tre mesi dopo, con la
          stessa regola R2: 15 marzo 2026 -> 15 giugno 2026,
          30 novembre 2026 -> 28 febbraio 2027.
      R4  L'annuale scade lo stesso giorno dell'anno successivo.
          Chi inizia il 29 febbraio scade il 28 febbraio dell'anno dopo.
      R5  Un tipo diverso da quelli elencati è un errore (ValueError).
    """
    if tipo == "mensile":
        return aggiungi_mesi(inizio, 1)

    if tipo == "trimestrale":
        return aggiungi_mesi(inizio, 3)

    if tipo == "annuale":
        anno = inizio.year + 1
        giorno = inizio.day
        ultimo = giorni_nel_mese(anno, inizio.month)
        if giorno > ultimo:
            giorno = ultimo
        return date(anno, inizio.month, giorno)

    raise ValueError("tipo di abbonamento sconosciuto: " + str(tipo))
