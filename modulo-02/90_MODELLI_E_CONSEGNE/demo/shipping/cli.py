from .model import Order
from .service import select


if __name__ == "__main__":
    sample = [
        Order("A", 1, False, 7),
        Order("B", 3, True, 0),
        Order("C", 1, False, 1),
    ]
    print(select(sample, capacity=3))

