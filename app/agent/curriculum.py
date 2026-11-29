from dataclasses import dataclass


@dataclass
class CurriculumTopic:
    topic_id: int
    title: str
    level: str
    description: str


class CurriculumManager:

    def __init__(self):

        self.topics = [
            CurriculumTopic(
                topic_id=1,
                title="Greetings and Introductions",
                level="A0",
                description="Basic greetings and introducing yourself."
            ),

            CurriculumTopic(
                topic_id=2,
                title="Personal Pronouns",
                level="A0",
                description="Learning Dutch personal pronouns."
            ),

            CurriculumTopic(
                topic_id=3,
                title="Verb Zijn",
                level="A0",
                description="Learning the Dutch verb 'zijn' (to be)."
            ),

            CurriculumTopic(
                topic_id=4,
                title="Numbers",
                level="A0",
                description="Learning Dutch numbers."
            ),

            CurriculumTopic(
                topic_id=5,
                title="Basic Questions",
                level="A0",
                description="Asking and answering simple questions."
            ),

            CurriculumTopic(
                topic_id=6,
                title="Articles De and Het",
                level="A1",
                description="Understanding Dutch definite articles."
            ),

            CurriculumTopic(
                topic_id=7,
                title="Regular Verbs",
                level="A1",
                description="Conjugating regular Dutch verbs."
            ),

            CurriculumTopic(
                topic_id=8,
                title="Sentence Structure",
                level="A1",
                description="Understanding basic Dutch word order."
            ),

            CurriculumTopic(
                topic_id=9,
                title="Family and People",
                level="A1",
                description="Vocabulary related to family and people."
            ),

            CurriculumTopic(
                topic_id=10,
                title="Negation",
                level="A1",
                description="Learning how to form negative sentences."
            )
        ]

        self.current_index = 0

    def get_current_topic(self) -> CurriculumTopic | None:

        if self.is_completed():
            return None

        return self.topics[self.current_index]

    def advance(self) -> CurriculumTopic | None:

        if not self.is_completed():
            self.current_index += 1

        return self.get_current_topic()

    def is_completed(self) -> bool:
        return self.current_index >= len(self.topics)

    def get_progress(self) -> tuple[int, int]:

        completed = self.current_index
        total = len(self.topics)

        return completed, total
