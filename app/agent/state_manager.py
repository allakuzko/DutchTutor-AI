from enum import Enum


class LessonState(Enum):
    TEACHING = "teaching"
    WAITING_FOR_ANSWER = "waiting_for_answer"
    EVALUATING = "evaluating"
    FEEDBACK = "feedback"
    COMPLETED = "completed"


class LearningStateManager:

    ALLOWED_TRANSITIONS = {
        LessonState.TEACHING: [
            LessonState.WAITING_FOR_ANSWER
        ],

        LessonState.WAITING_FOR_ANSWER: [
            LessonState.EVALUATING
        ],

        LessonState.EVALUATING: [
            LessonState.FEEDBACK,
            LessonState.WAITING_FOR_ANSWER
        ],

        LessonState.FEEDBACK: [
            LessonState.WAITING_FOR_ANSWER,
            LessonState.TEACHING,
            LessonState.COMPLETED
        ],

        LessonState.COMPLETED: []
    }

    def __init__(self):
        self.current_state = LessonState.TEACHING
        self.current_exercise = None
        self.last_evaluation = None
        self.attempt_count = 0

    def transition_to(self, new_state: LessonState):

        allowed_states = self.ALLOWED_TRANSITIONS[
            self.current_state
        ]

        if new_state not in allowed_states:
            raise ValueError(
                f"Invalid transition: "
                f"{self.current_state.value} -> "
                f"{new_state.value}"
            )

        self.current_state = new_state

    def set_exercise(self, exercise: str):

        if not exercise.strip():
            raise ValueError("Exercise cannot be empty!")

        self.current_exercise = exercise
        self.last_evaluation = None
        self.attempt_count = 0

        self.transition_to(
            LessonState.WAITING_FOR_ANSWER
        )

    def start_evaluation(self):

        if self.current_exercise is None:
            raise ValueError("No active exercise!")

        self.transition_to(
            LessonState.EVALUATING
        )

        self.attempt_count += 1

    def set_evaluation(self, result):

        if self.current_state != LessonState.EVALUATING:
            raise ValueError(
                "Cannot save evaluation outside EVALUATING state!"
            )

        self.last_evaluation = result

        self.transition_to(
            LessonState.FEEDBACK
        )

    def get_current_state(self):
        return self.current_state

    def get_exercise(self):
        return self.current_exercise

    def get_last_evaluation(self):
        return self.last_evaluation

    def get_attempt_count(self):
        return self.attempt_count


    def reset(self):

        if self.current_state != LessonState.COMPLETED:
            raise ValueError(
                "Cannot reset an unfinished lesson!"
            )

        self.current_state = LessonState.TEACHING
        self.current_exercise = None
        self.last_evaluation = None
        self.attempt_count = 0

    def cancel_evaluation(self):

        if self.current_state != LessonState.EVALUATING:
            raise ValueError(
                "No evaluation to cancel!"
            )

        self.attempt_count -= 1

        self.transition_to(
            LessonState.WAITING_FOR_ANSWER
        )