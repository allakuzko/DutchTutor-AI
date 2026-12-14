
from app.agent.learning_engine import LearningEngine
from app.agent.state_manager import LessonState


def main():

    engine = LearningEngine()

    # 1. Start the first lesson
    lesson = engine.start_lesson()

    print("\nTOPIC:", lesson.topic)
    print("\nEXPLANATION:", lesson.explanation)
    print("\nEXERCISE:", lesson.exercise)

    # 2. Practice until the exercise is completed
    while engine.state_manager.get_current_state() != LessonState.COMPLETED:

        answer = input("\nYour answer: ")

        result = engine.submit_answer(answer)

        print("\nEVALUATION:")
        print(result.model_dump_json(indent=2))

        feedback = engine.process_feedback()

        print("\nFEEDBACK:")
        print(feedback)

    # 3. Complete the curriculum lesson
    completion = engine.complete_lesson()

    print("\nLESSON COMPLETED!")

    completed, total = completion["progress"]

    print(f"Progress: {completed}/{total}")

    # 4. Start the next lesson
    if completion["completed"]:
        print("\nCongratulations! You completed the curriculum!")

    else:
        next_topic = completion["next_topic"]

        print("\nNEXT TOPIC:")
        print(next_topic.title)

        next_lesson = engine.start_lesson()

        print("\nNEXT LESSON:")
        print(next_lesson.topic)


if __name__ == "__main__":
    main()
