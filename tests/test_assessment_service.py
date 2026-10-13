import unittest

from app import app
from services.recommendation_service import (
    get_latest_assessment,
    AssessmentNotFoundError,
)


class TestLatestAssessment(unittest.TestCase):

    def setUp(self):
        self.app_context = app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def test_invalid_domain_is_rejected(self):
        with self.assertRaises(ValueError):
            get_latest_assessment(1, "invalid")

    def test_invalid_user_id_is_rejected(self):
        with self.assertRaises(ValueError):
            get_latest_assessment(0, "skin")

    def test_missing_assessment_raises_error(self):
        # User ID 1 has no skin assessment in the current database.
        with self.assertRaises(AssessmentNotFoundError):
            get_latest_assessment(1, "skin")


if __name__ == "__main__":
    unittest.main()