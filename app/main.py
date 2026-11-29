from app.agent.tutor import DutchTutor


def main():
    tutor = DutchTutor()

    print("=" * 50)
    print("Welcome to DutchTutor AI!")
    print("Your personal Dutch language tutor.")
    print("Type 'exit' to end the conversation.")
    print("=" * 50)

    # Start the first lesson
    response = tutor.send_message(
        "Start our first Dutch lesson. "
        "Introduce the topic and teach me the basics."
    )

    print("\nDutchTutor AI:")
    print(response)

    # Conversation loop
    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            print("\nThank you for studying Dutch with me!")
            break

        if not user_input:
            continue

        try:
            response = tutor.send_message(user_input)
            print("\nDutchTutor AI:")
            print(response)

        except Exception as error:
            print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()
