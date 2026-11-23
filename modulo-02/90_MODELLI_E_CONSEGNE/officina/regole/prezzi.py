"""Calcolo di un carrello didattico; importi in euro con Decimal."""

from decimal import Decimal, ROUND_HALF_UP


CENT = Decimal("0.01")
SOGLIA_SPEDIZIONE = Decimal("50.00")
COSTO_SPEDIZIONE = Decimal("6.00")


def totale_carrello(righe: list[tuple[Decimal, int]], voucher: Decimal = Decimal("0")) -> Decimal:
    """Applica voucher, poi valuta la soglia di spedizione sul netto."""
    if voucher < 0:
        raise ValueError("voucher negativo")
    if any(prezzo < 0 or quantita < 0 for prezzo, quantita in righe):
        raise ValueError("prezzo o quantità negativa")
    subtotale = sum((prezzo * quantita for prezzo, quantita in righe), Decimal("0"))
    netto = max(Decimal("0"), subtotale - voucher)
    spedizione = Decimal("0") if netto >= SOGLIA_SPEDIZIONE else COSTO_SPEDIZIONE
    return (netto + spedizione).quantize(CENT, rounding=ROUND_HALF_UP)
