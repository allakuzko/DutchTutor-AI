
from app.agent.evaluator import AnswerEvaluator


def main():
    evaluator = AnswerEvaluator()

    exercise = "Introduce yourself in Dutch using 'Ik ben ...'"

    test_answers = [
        "Hallo, ik ben Alla.",
        "Hallo, ik is Alla."
    ]

    for answer in test_answers:
        print("\n" + "=" * 50)
        print(f"Student's answer: {answer}")

        result = evaluator.evaluate(
            answer=answer,
            exercise=exercise
        )

        print("\nEvaluation:")
        print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
