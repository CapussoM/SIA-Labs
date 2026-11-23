import unittest
from decimal import Decimal
from billing.discount import net_price


class DiscountBugTest(unittest.TestCase):
    def test_ten_percent_of_one_hundred(self):
        self.assertEqual(net_price(Decimal("100"), Decimal("10")), Decimal("90.00"))


if __name__ == "__main__":
    unittest.main()

