import unittest

from app.agent.curriculum import CurriculumManager


class TestCurriculumManager(unittest.TestCase):

    def setUp(self):
        self.curriculum = CurriculumManager()

    def test_initial_topic(self):

        topic = self.curriculum.get_current_topic()

        self.assertEqual(topic.topic_id, 1)
        self.assertEqual(
            topic.title,
            "Greetings and Introductions"
        )

    def test_initial_progress(self):

        self.assertEqual(
            self.curriculum.get_progress(),
            (0, 10)
        )

    def test_advance_to_next_topic(self):

        topic = self.curriculum.advance()

        self.assertEqual(topic.topic_id, 2)
        self.assertEqual(
            topic.title,
            "Personal Pronouns"
        )

        self.assertEqual(
            self.curriculum.get_progress(),
            (1, 10)
        )

    def test_complete_entire_curriculum(self):

        for _ in range(10):
            self.curriculum.advance()

        self.assertTrue(
            self.curriculum.is_completed()
        )

        self.assertIsNone(
            self.curriculum.get_current_topic()
        )

        self.assertEqual(
            self.curriculum.get_progress(),
            (10, 10)
        )

    def test_cannot_advance_beyond_curriculum(self):

        for _ in range(10):
            self.curriculum.advance()

        topic = self.curriculum.advance()

        self.assertIsNone(topic)

        self.assertEqual(
            self.curriculum.get_progress(),
            (10, 10)
        )


if __name__ == "__main__":
    unittest.main()
