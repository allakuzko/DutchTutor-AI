
from app.agent.curriculum import CurriculumManager


def main():

    curriculum = CurriculumManager()

    print("INITIAL TOPIC:")
    print(curriculum.get_current_topic())

    print("\nPROGRESS:")
    print(curriculum.get_progress())

    # Move through the curriculum
    for _ in range(3):

        topic = curriculum.advance()

        print("\nNEXT TOPIC:")
        print(topic)

        print("PROGRESS:")
        print(curriculum.get_progress())

    print("\nIS CURRICULUM COMPLETED?")
    print(curriculum.is_completed())


if __name__ == "__main__":
    main()
