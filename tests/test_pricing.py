import unittest

from app.pricing import apply_coupon, calculate_order_total, calculate_subtotal


class TestPricing(unittest.TestCase):
    def test_calculate_subtotal(self):
        items = [
            {"price": 25.0, "quantity": 2},
            {"price": 10.5, "quantity": 1},
        ]
        self.assertEqual(calculate_subtotal(items), 60.5)

    def test_negative_price_raises(self):
        with self.assertRaises(ValueError):
            calculate_subtotal([{"price": -5.0, "quantity": 1}])

    def test_apply_coupon_reduces_price(self):
        self.assertEqual(apply_coupon(100.0, "SAVE10"), 90.0)
        self.assertEqual(apply_coupon(200.0, "save20"), 160.0)

    def test_calculate_order_total_with_coupon_and_tax(self):
        items = [{"price": 50.0, "quantity": 2}]
        total = calculate_order_total(items, tax_rate=0.10, coupon_code="SAVE10")
        self.assertEqual(total, 99.0)


if __name__ == "__main__":
    unittest.main()
