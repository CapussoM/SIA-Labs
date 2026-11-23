from .model import Order


def rank(orders: list[Order]) -> list[Order]:
    """Regola *assunta* per la demo: urgenza, attesa, ID."""
    return sorted(orders, key=lambda o: (not o.urgent, -o.days_waiting, o.id))

