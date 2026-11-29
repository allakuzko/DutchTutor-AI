
from app.agent.tutor import DutchTutor


def main():

    tutor = DutchTutor()

    lesson = tutor.generate_lesson()

    print("\nTOPIC:")
    print(lesson.topic)

    print("\nLEVEL:")
    print(lesson.level)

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

    print("\nJSON:")
    print(lesson.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
