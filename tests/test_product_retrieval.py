import unittest

from app import app
from services.recommendation_service import get_eligible_products


class TestEligibleProducts(unittest.TestCase):

    def setUp(self):
        self.app_context = app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def test_invalid_domain_is_rejected(self):
        with self.assertRaises(ValueError):
            get_eligible_products("invalid")

    def test_skin_products_have_correct_domain(self):
        products = get_eligible_products("skin")

        for product in products:
            self.assertEqual(product.domain, "skin")
            self.assertTrue(product.is_active)
            self.assertNotEqual(
                product.availability_status,
                "unavailable",
            )


if __name__ == "__main__":
    unittest.main()