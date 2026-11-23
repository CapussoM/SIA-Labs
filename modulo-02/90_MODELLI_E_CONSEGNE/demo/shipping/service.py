from .model import Decision, Order
from .policy import rank


def select(orders: list[Order], capacity: int) -> Decision:
    if capacity < 0:
        raise ValueError("capacity must be non-negative")
    if any(order.packages <= 0 or order.days_waiting < 0 for order in orders):
        raise ValueError("invalid order")
    if len({order.id for order in orders}) != len(orders):
        raise ValueError("duplicate order id")
    accepted, deferred = [], []
    remaining = capacity
    for order in rank(orders):
        if order.packages <= remaining:
            accepted.append(order.id)
            remaining -= order.packages
        else:
            deferred.append(order.id)
    return Decision(tuple(accepted), tuple(deferred))

