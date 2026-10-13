import unittest
from decimal import Decimal
from types import SimpleNamespace

from services.recommendation_service import filter_products_by_budget


class TestBudgetFilter(unittest.TestCase):

    def setUp(self):
        self.products = [
            SimpleNamespace(
                name="Affordable Product",
                price_amount=Decimal("350.00"),
                price_currency="INR",
            ),
            SimpleNamespace(
                name="Expensive Product",
                price_amount=Decimal("650.00"),
                price_currency="INR",
            ),
            SimpleNamespace(
                name="Unknown Price Product",
                price_amount=None,
                price_currency=None,
            ),
            SimpleNamespace(
                name="Different Currency Product",
                price_amount=Decimal("10.00"),
                price_currency="USD",
            ),
        ]

    def test_only_affordable_matching_currency_products_pass(self):
        result = filter_products_by_budget(
            self.products,
            Decimal("500.00"),
            "INR",
        )

        self.assertEqual(
            [product.name for product in result],
            ["Affordable Product"],
        )

    def test_product_at_exact_budget_passes(self):
        product = SimpleNamespace(
            name="Exact Budget Product",
            price_amount=Decimal("500.00"),
            price_currency="INR",
        )

        result = filter_products_by_budget(
            [product],
            Decimal("500.00"),
            "INR",
        )

        self.assertEqual(result, [product])

    def test_negative_budget_is_rejected(self):
        with self.assertRaises(ValueError):
            filter_products_by_budget(
                self.products,
                Decimal("-1.00"),
                "INR",
            )

    def test_invalid_currency_is_rejected(self):
        with self.assertRaises(ValueError):
            filter_products_by_budget(
                self.products,
                Decimal("500.00"),
                "IN",
            )

    def test_zero_budget_only_allows_zero_price_products(self):
        free_product = SimpleNamespace(
            name="Free Product",
            price_amount=Decimal("0.00"),
            price_currency="INR",
        )

        result = filter_products_by_budget(
            [free_product] + self.products,
            Decimal("0.00"),
            "INR",
        )

        self.assertEqual(result, [free_product])



if __name__ == "__main__":
    unittest.main()
