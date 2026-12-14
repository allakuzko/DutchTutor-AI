
import unittest
from unittest.mock import patch, MagicMock

from app.agent.session_manager import (
    create_session,
    get_engine,
    delete_session
)


class TestSessionManager(unittest.TestCase):

    def setUp(self):
        self.engine_patcher = patch(
            "app.agent.session_manager.LearningEngine"
        )

        self.mock_engine_class = self.engine_patcher.start()

        self.addCleanup(self.engine_patcher.stop)

        self.engine_a = MagicMock()
        self.engine_b = MagicMock()

        self.mock_engine_class.side_effect = [
            self.engine_a,
            self.engine_b
        ]

        self.session_ids = []

    def tearDown(self):
        for session_id in self.session_ids:
            delete_session(session_id)

    def create_test_session(self):
        session_id = create_session()
        self.session_ids.append(session_id)
        return session_id

    def test_create_session(self):
        session_id = self.create_test_session()

        self.assertIsInstance(session_id, str)
        self.assertTrue(session_id)

        self.mock_engine_class.assert_called_once()

    def test_create_unique_sessions(self):
        session_a = self.create_test_session()
        session_b = self.create_test_session()

        self.assertNotEqual(session_a, session_b)

    def test_sessions_have_separate_engines(self):
        session_a = self.create_test_session()
        session_b = self.create_test_session()

        engine_a = get_engine(session_a)
        engine_b = get_engine(session_b)

        self.assertIs(engine_a, self.engine_a)
        self.assertIs(engine_b, self.engine_b)

        self.assertIsNot(engine_a, engine_b)

    def test_get_engine_for_unknown_session(self):
        with self.assertRaises(ValueError):
            get_engine("non-existent-session")

    def test_delete_session(self):
        session_id = self.create_test_session()

        engine = get_engine(session_id)

        self.assertIs(engine, self.engine_a)

        delete_session(session_id)

        with self.assertRaises(ValueError):
            get_engine(session_id)

        self.session_ids.remove(session_id)

    def test_delete_unknown_session(self):
        # Deleting a non-existent session should not raise an error.
        delete_session("unknown-session")


if __name__ == "__main__":
    unittest.main()
