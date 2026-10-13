import unittest
from unittest.mock import MagicMock, patch

from services.recommendation_service import find_matching_products


class TestConcernMatching(unittest.TestCase):

    def setUp(self):
        self.assessment = MagicMock()
        self.assessment.id = 1
        self.assessment.domain = "skin"

    @patch("services.recommendation_service.db.session")
    def test_no_concerns_returns_empty_list(self, mock_session):
        mock_session.scalars.return_value.all.return_value = []

        result = find_matching_products(self.assessment)

        self.assertEqual(result, [])

    @patch("services.recommendation_service.db.session")
    def test_matching_concern_returns_matching_products(self, mock_session):
        mock_session.scalars.return_value.all.side_effect = [
            ["acne"],
            ["Test Gentle Cleanser"],
        ]

        result = find_matching_products(self.assessment)

        self.assertEqual(result, ["Test Gentle Cleanser"])
        self.assertEqual(mock_session.scalars.call_count, 2)

    @patch("services.recommendation_service.db.session")
    def test_concern_without_matching_products_returns_empty_list(
        self, mock_session
    ):
        mock_session.scalars.return_value.all.side_effect = [
            ["acne"],
            [],
        ]

        result = find_matching_products(self.assessment)

        self.assertEqual(result, [])
        self.assertEqual(mock_session.scalars.call_count, 2)


if __name__ == "__main__":
    unittest.main()
