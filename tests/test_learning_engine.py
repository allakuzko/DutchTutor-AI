
from app.agent.learning_engine import LearningEngine


def main():

    engine = LearningEngine()

    topic = engine.curriculum.get_current_topic()

    print("\nCURRICULUM TOPIC:")
    print(topic.title)
    print("Level:", topic.level)
    # 1. Generate lesson
    lesson = engine.start_lesson()

    print("\nTOPIC:")
    print(lesson.topic)

    print("\nEXPLANATION:")
    print(lesson.explanation)

    print("\nVOCABULARY:")

    for item in lesson.vocabulary:
        print(f"{item.dutch} — {item.english}")

    print("\nEXAMPLES:")

    for example in lesson.examples:
        print(f"{example.dutch} — {example.english}")

    print("\nEXERCISE:")
    print(lesson.exercise)

    # 2. Get student's answer
    answer = input("\nYour answer: ")

    # 3. Evaluate answer
    result = engine.submit_answer(answer)

    print("\nEVALUATION:")
    print(result.model_dump_json(indent=2))

    # 4. Process feedback
    feedback = engine.process_feedback()

    print("\nFEEDBACK:")
    print(feedback)

    print("\nCURRENT STATE:")
    print(engine.state_manager.get_current_state())


if __name__ == "__main__":
    main()
