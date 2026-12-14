import unittest

from app.agent.learner_profile import LearnerProfile


class TestLearnerProfile(unittest.TestCase):

    def test_create_valid_profile(self):
        profile = LearnerProfile(
            target_language="nl",
            explanation_language="en",
            level="A0"
        )

        self.assertEqual(profile.target_language, "nl")
        self.assertEqual(profile.explanation_language, "en")
        self.assertEqual(profile.level, "A0")

    def test_unsupported_language(self):
        with self.assertRaises(ValueError):
            LearnerProfile(
                target_language="xyz",
                explanation_language="en",
                level="A0"
            )

    def test_unsupported_level(self):
        with self.assertRaises(ValueError):
            LearnerProfile(
                target_language="nl",
                explanation_language="en",
                level="C1"
            )