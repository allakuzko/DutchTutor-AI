
from app.agent.state_manager import (
    LearningStateManager,
    LessonState
)

from app.agent.evaluator import EvaluationResult


def main():

    manager = LearningStateManager()

    # 1. Set exercise
    exercise = "Introduce yourself using 'Ik ben ...'"

    manager.set_exercise(exercise)

    print("Exercise:", manager.get_exercise())
    print("State:", manager.get_current_state())

    # 2. Start evaluation
    manager.start_evaluation()

    print("Attempts:", manager.get_attempt_count())
    print("State:", manager.get_current_state())

    # 3. Simulate evaluator result
    result = EvaluationResult(
        status="correct",
        original_answer="Hallo, ik ben Alla.",
        corrected_answer="Hallo, ik ben Alla.",
        explanation="Your sentence is grammatically correct.",
        error_type="none",
        encouragement="Excellent work!",
        should_repeat=False
    )

    manager.set_evaluation(result)

    print("Evaluation:", manager.get_last_evaluation())
    print("State:", manager.get_current_state())


if __name__ == "__main__":
    main()
