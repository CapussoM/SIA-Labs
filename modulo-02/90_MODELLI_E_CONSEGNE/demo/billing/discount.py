from decimal import Decimal


def net_price(price: Decimal, discount_percent: Decimal) -> Decimal:
    """Calcola il prezzo netto. BUG intenzionale: 10 è trattato come 10.0."""
    if price < 0 or not 0 <= discount_percent <= 100:
        raise ValueError("invalid price or discount")
    return (price * (1 - discount_percent)).quantize(Decimal("0.01"))

