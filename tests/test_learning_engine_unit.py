import unittest
from unittest.mock import patch, Mock

from app.agent.learning_engine import LearningEngine
from app.agent.lesson import Lesson
from app.agent.evaluator import EvaluationResult
from app.agent.state_manager import LessonState


class TestLearningEngine(unittest.TestCase):

    def setUp(self):

        self.tutor_patcher = patch(
            "app.agent.learning_engine.DutchTutor"
        )

        self.evaluator_patcher = patch(
            "app.agent.learning_engine.AnswerEvaluator"
        )

        self.mock_tutor_class = self.tutor_patcher.start()
        self.mock_evaluator_class = self.evaluator_patcher.start()

        self.mock_tutor = self.mock_tutor_class.return_value
        self.mock_evaluator = self.mock_evaluator_class.return_value

        self.engine = LearningEngine()

        self.lesson = Lesson(
            topic="Greetings and Introductions",
            level="A0",
            explanation="Basic Dutch greetings.",
            vocabulary=[
                {
                    "dutch": "Hallo",
                    "english": "Hello"
                }
            ],
            examples=[
                {
                    "dutch": "Hallo, ik ben Anna.",
                    "english": "Hello, I am Anna."
                }
            ],
            exercise="Introduce yourself using 'Ik ben ...'"
        )

        self.mock_tutor.generate_lesson.return_value = self.lesson

    def tearDown(self):
        self.tutor_patcher.stop()
        self.evaluator_patcher.stop()


    def test_start_lesson(self):

        lesson = self.engine.start_lesson()

        self.assertEqual(
            lesson.topic,
            "Greetings and Introductions"
        )

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.WAITING_FOR_ANSWER
        )

        self.mock_tutor.generate_lesson.assert_called_once()

    def test_retry_after_incorrect_answer(self):

        self.engine.start_lesson()

        evaluation = EvaluationResult(
            status="incorrect",
            original_answer="Hallo, ik is Alla.",
            corrected_answer="Hallo, ik ben Alla.",
            explanation="Use 'ben' with 'ik'.",
            error_type="grammar",
            encouragement="Keep practicing!",
            should_repeat=True
        )

        self.mock_evaluator.evaluate.return_value = evaluation

        self.engine.submit_answer("Hallo, ik is Alla.")

        feedback = self.engine.process_feedback()

        self.assertIn("Try again", feedback)

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.WAITING_FOR_ANSWER
        )
    def test_complete_exercise(self):

        self.engine.start_lesson()

        evaluation = EvaluationResult(
            status="correct",
            original_answer="Hallo, ik ben Alla.",
            corrected_answer="Hallo, ik ben Alla.",
            explanation="Correct!",
            error_type="none",
            encouragement="Well done!",
            should_repeat=False
        )

        self.mock_evaluator.evaluate.return_value = evaluation

        self.engine.submit_answer("Hallo, ik ben Alla.")

        feedback = self.engine.process_feedback()

        self.assertIn("Exercise completed", feedback)

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.COMPLETED
        )

    def test_complete_lesson_and_advance_curriculum(self):

        self.engine.start_lesson()

        evaluation = EvaluationResult(
            status="correct",
            original_answer="Hallo, ik ben Alla.",
            corrected_answer="Hallo, ik ben Alla.",
            explanation="Correct!",
            error_type="none",
            encouragement="Excellent!",
            should_repeat=False
        )

        self.mock_evaluator.evaluate.return_value = evaluation

        self.engine.submit_answer("Hallo, ik ben Alla.")
        self.engine.process_feedback()

        completion = self.engine.complete_lesson()

        self.assertEqual(completion["progress"], (1, 10))

        self.assertEqual(
            completion["next_topic"].title,
            "Personal Pronouns"
        )

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.TEACHING
        )

    def test_submit_answer_before_lesson(self):

        with self.assertRaises(ValueError):
            self.engine.submit_answer("Hallo!")

        self.mock_evaluator.evaluate.assert_not_called()

    def test_start_lesson_twice(self):

        self.engine.start_lesson()

        with self.assertRaises(ValueError):
            self.engine.start_lesson()

        self.mock_tutor.generate_lesson.assert_called_once()

    def test_evaluator_error(self):

        self.engine.start_lesson()

        self.mock_evaluator.evaluate.side_effect = RuntimeError(
            "Gemini API unavailable"
        )

        with self.assertRaises(RuntimeError):
            self.engine.submit_answer("Hallo, ik ben Alla.")

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.WAITING_FOR_ANSWER
        )

        self.assertEqual(
            self.engine.state_manager.get_attempt_count(),
            0
        )

    def test_maximum_attempts(self):

        self.engine.start_lesson()

        evaluation = EvaluationResult(
            status="incorrect",
            original_answer="Hallo, ik is Alla.",
            corrected_answer="Hallo, ik ben Alla.",
            explanation="Use 'ben' with 'ik'.",
            error_type="grammar",
            encouragement="Keep practicing!",
            should_repeat=True
        )

        self.mock_evaluator.evaluate.return_value = evaluation

        for attempt in range(3):

            self.engine.submit_answer(
                "Hallo, ik is Alla."
            )

            feedback = self.engine.process_feedback()

            if attempt < 2:
                self.assertEqual(
                    self.engine.state_manager.get_current_state(),
                    LessonState.WAITING_FOR_ANSWER
                )

            else:
                self.assertEqual(
                    self.engine.state_manager.get_current_state(),
                    LessonState.COMPLETED
                )

                self.assertIn(
                    "maximum number of attempts",
                    feedback
                )

        self.assertEqual(
            self.engine.state_manager.get_attempt_count(),
            3
        )

    def test_complete_unfinished_lesson(self):

        self.engine.start_lesson()

        with self.assertRaises(ValueError):
            self.engine.complete_lesson()

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.WAITING_FOR_ANSWER
        )

    def test_complete_entire_curriculum(self):

        self.engine.start_lesson()

        evaluation = EvaluationResult(
            status="correct",
            original_answer="Hallo, ik ben Alla.",
            corrected_answer="Hallo, ik ben Alla.",
            explanation="Correct!",
            error_type="none",
            encouragement="Well done!",
            should_repeat=False
        )

        self.mock_evaluator.evaluate.return_value = evaluation

        self.engine.submit_answer("Hallo, ik ben Alla.")
        self.engine.process_feedback()

        # Simulate reaching the final curriculum topic.
        self.engine.curriculum.current_index = (
                len(self.engine.curriculum.topics) - 1
        )

        result = self.engine.complete_lesson()

        self.assertTrue(result["completed"])
        self.assertIsNone(result["next_topic"])

        completed, total = result["progress"]

        self.assertEqual(completed, total)

    def test_curriculum_progress_after_lesson(self):

        self.engine.start_lesson()

        evaluation = EvaluationResult(
            status="correct",
            original_answer="Hallo, ik ben Alla.",
            corrected_answer="Hallo, ik ben Alla.",
            explanation="Correct!",
            error_type="none",
            encouragement="Well done!",
            should_repeat=False
        )

        self.mock_evaluator.evaluate.return_value = evaluation

        self.engine.submit_answer("Hallo, ik ben Alla.")
        self.engine.process_feedback()

        result = self.engine.complete_lesson()

        completed, total = result["progress"]

        self.assertEqual(completed, 1)
        self.assertEqual(total, 10)

        self.assertFalse(result["completed"])
        self.assertIsNotNone(result["next_topic"])

    def test_dependency_injection(self):

        tutor = Mock()
        evaluator = Mock()

        engine = LearningEngine(
            tutor=tutor,
            evaluator=evaluator
        )

        self.assertIs(engine.tutor, tutor)
        self.assertIs(engine.evaluator, evaluator)

    def test_lesson_generation_error(self):

        self.mock_tutor.generate_lesson.side_effect = RuntimeError(
            "Gemini API unavailable"
        )

        with self.assertRaises(RuntimeError):
            self.engine.start_lesson()

        self.assertIsNone(self.engine.current_lesson)

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.TEACHING
        )

    def test_empty_answer_error(self):

        self.engine.start_lesson()

        with self.assertRaises(ValueError):
            self.engine.submit_answer("   ")

        self.assertEqual(
            self.engine.state_manager.get_current_state(),
            LessonState.WAITING_FOR_ANSWER
        )

        self.assertEqual(
            self.engine.state_manager.get_attempt_count(),
            0
        )

if __name__ == "__main__":
     unittest.main()