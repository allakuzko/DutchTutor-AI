from app.agent.tutor import DutchTutor
from app.agent.evaluator import AnswerEvaluator, EvaluationResult
from app.agent.state_manager import (
    LearningStateManager,
    LessonState
)
from app.agent.lesson import Lesson

from app.agent.curriculum import CurriculumManager

class LearningEngine:

    MAX_ATTEMPTS = 3

    def __init__(self):
        self.tutor = DutchTutor()
        self.evaluator = AnswerEvaluator()
        self.state_manager = LearningStateManager()

        self.curriculum = CurriculumManager()

        self.current_lesson: Lesson | None = None


    def start_lesson(self) -> Lesson:

        if self.state_manager.get_current_state() != LessonState.TEACHING:
            raise ValueError("A lesson has already started!")

        # Get current topic from curriculum.
        topic = self.curriculum.get_current_topic()

        if topic is None:
            raise ValueError("The curriculum is completed!")

        # Generate lesson using curriculum information.
        lesson = self.tutor.generate_lesson(
            topic_title=topic.title,
            level=topic.level,
            description=topic.description
        )

        self.current_lesson = lesson

        # Save exercise.
        self.state_manager.set_exercise(
            lesson.exercise
        )

        return lesson


    def submit_answer(self, answer: str) -> EvaluationResult:

        if self.state_manager.get_current_state() != LessonState.WAITING_FOR_ANSWER:
            raise ValueError("The system is not waiting for an answer!")

        exercise = self.state_manager.get_exercise()

        self.state_manager.start_evaluation()

        try:
            result = self.evaluator.evaluate(
                answer=answer,
                exercise=exercise
            )

            self.state_manager.set_evaluation(result)

            return result

        except Exception:
            self.state_manager.transition_to(
                LessonState.WAITING_FOR_ANSWER
            )
            raise

    def process_feedback(self) -> str:

        if self.state_manager.get_current_state() != LessonState.FEEDBACK:
            raise ValueError("No evaluation available for feedback!")

        result = self.state_manager.get_last_evaluation()

        feedback = [
            f"Result: {result.status.upper()}",
            f"Your answer: {result.original_answer}",
            f"Correct answer: {result.corrected_answer}",
            f"Explanation: {result.explanation}",
            result.encouragement
        ]

        should_retry = (
            result.should_repeat
            and result.status != "correct"
            and self.state_manager.get_attempt_count() < self.MAX_ATTEMPTS
        )

        if should_retry:
            self.state_manager.transition_to(
                LessonState.WAITING_FOR_ANSWER
            )

            feedback.append(
                "\nTry again! You can do it."
            )

        else:
            self.state_manager.transition_to(
                LessonState.COMPLETED
            )

            if result.status != "correct" and result.should_repeat:
                feedback.append(
                    "\nYou have reached the maximum number of attempts."
                )

            feedback.append(
                "\nExercise completed!"
            )

        return "\n".join(feedback)
