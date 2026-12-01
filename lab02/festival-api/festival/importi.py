"""Utilità per gli importi in euro."""
from decimal import Decimal, ROUND_HALF_UP

CENTESIMO = Decimal('0.01')


def euro(valore):
    """Converte un numero in Decimal senza errori di virgola mobile."""
    return Decimal(str(valore))


def arrotonda(importo):
    """Arrotonda un importo al centesimo."""
    return euro(importo).quantize(CENTESIMO, rounding=ROUND_HALF_UP)
