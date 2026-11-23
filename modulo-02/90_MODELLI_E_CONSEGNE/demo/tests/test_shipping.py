import unittest

from shipping.model import Order
from shipping.service import select


class ShippingTests(unittest.TestCase):
    def test_specified_example(self):
        orders = [Order("A", 1, False, 7), Order("B", 1, True, 0)]
        self.assertEqual(select(orders, 1).accepted, ("B",))

    def test_capacity_not_exceeded(self):
        orders = [Order("A", 2, False, 1), Order("B", 2, False, 0)]
        self.assertEqual(select(orders, 2).accepted, ("A",))

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            select([Order("A", 0, False, 0)], 3)


if __name__ == "__main__":
    unittest.main()

