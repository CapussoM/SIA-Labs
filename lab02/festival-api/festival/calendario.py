"""Calendario del festival: giornate e date."""
from datetime import date

EDIZIONE = 2026

GIORNATE = {
    'VEN': date(2026, 7, 10),
    'SAB': date(2026, 7, 11),
    'DOM': date(2026, 7, 12),
}

APERTURA_VENDITE = date(2026, 1, 15)


def data_giornata(giornata):
    """Restituisce la data di una giornata del festival (VEN, SAB, DOM)."""
    if giornata not in GIORNATE:
        raise ValueError(f'Giornata sconosciuta: {giornata}')
    return GIORNATE[giornata]


def giorni_mancanti(da, a):
    """Giorni di calendario da `da` ad `a` (negativo se `a` è nel passato)."""
    return (a - da).days


def vendite_aperte(oggi):
    """True se la biglietteria è aperta nella data indicata."""
    return APERTURA_VENDITE <= oggi <= GIORNATE['DOM']
