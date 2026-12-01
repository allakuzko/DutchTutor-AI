
import gradio as gr

from app.agent.state_manager import LessonState
from app.agent.session_manager import (
    create_session,
    get_engine,
    delete_session
)


def create_interface():

    def format_lesson(lesson):

        vocabulary = "\n".join(
            f"- {item.dutch} — {item.english}"
            for item in lesson.vocabulary
        )

        examples = "\n".join(
            f"- {item.dutch} — {item.english}"
            for item in lesson.examples
        )

        return f"""
# {lesson.topic}

**Level:** {lesson.level}

## Explanation

{lesson.explanation}

## Vocabulary

{vocabulary}

## Examples

{examples}

## Exercise

{lesson.exercise}
"""

    def start_lesson(session_id):

        if session_id is None:
            session_id = create_session()

        engine = get_engine(session_id)

        if engine.current_lesson is not None:
            completed, total = engine.curriculum.get_progress()

            return (
                session_id,
                "You already have an active lesson. Finish it first!",
                f"{completed} / {total} lessons completed",
                [],
                gr.Button(
                    interactive=(
                        engine.state_manager.get_current_state()
                        == LessonState.COMPLETED
                    )
                )
            )

        lesson = engine.start_lesson()

        completed, total = engine.curriculum.get_progress()

        initial_message = [
            {
                "role": "assistant",
                "content": (
                    "Welcome! Let's practice Dutch. "
                    "Send your answer to the exercise above."
                )
            }
        ]

        return (
            session_id,
            format_lesson(lesson),
            f"{completed} / {total} lessons completed",
            initial_message,
            gr.Button(interactive=False)
        )

    def submit_answer(message, history, session_id):

        if not message.strip():
            return "", history, gr.Button(interactive=False)

        if session_id is None:
            history.append({
                "role": "assistant",
                "content": "Please start a lesson first."
            })

            return "", history, gr.Button(interactive=False)

        try:
            engine = get_engine(session_id)

        except ValueError:
            history.append({
                "role": "assistant",
                "content": "Your session has expired. Please start a new lesson."
            })

            return "", history, gr.Button(interactive=False)

        if engine.state_manager.get_current_state() != LessonState.WAITING_FOR_ANSWER:
            history.append({
                "role": "assistant",
                "content": "The system is not waiting for an answer."
            })

            return "", history, gr.Button(interactive=False)

        try:
            engine.submit_answer(message)
            feedback = engine.process_feedback()

        except Exception as error:
            history.append({
                "role": "assistant",
                "content": f"Sorry, an error occurred: {error}"
            })

            return "", history, gr.Button(interactive=False)

        history.append({
            "role": "user",
            "content": message
        })

        history.append({
            "role": "assistant",
            "content": feedback
        })

        is_completed = (
            engine.state_manager.get_current_state()
            == LessonState.COMPLETED
        )

        return (
            "",
            history,
            gr.Button(interactive=is_completed)
        )

    def next_lesson(session_id):

        if session_id is None:
            return (
                "Please start a lesson first.",
                "0 / 10 lessons completed",
                [],
                gr.Button(interactive=False)
            )

        try:
            engine = get_engine(session_id)

            completion = engine.complete_lesson()

            completed, total = completion["progress"]

            if completion["completed"]:
                return (
                    "# Congratulations!\n\n"
                    "You have completed the entire Dutch course!",
                    f"{completed} / {total} lessons completed",
                    [
                        {
                            "role": "assistant",
                            "content": (
                                "Congratulations! You have completed "
                                "the curriculum!"
                            )
                        }
                    ],
                    gr.Button(interactive=False)
                )

            lesson = engine.start_lesson()

            return (
                format_lesson(lesson),
                f"{completed} / {total} lessons completed",
                [
                    {
                        "role": "assistant",
                        "content": (
                            "Great job! Let's move on to the next lesson."
                        )
                    }
                ],
                gr.Button(interactive=False)
            )

        except Exception as error:
            return (
                f"An error occurred: {error}",
                "Progress unavailable",
                [],
                gr.Button(interactive=False)
            )

    with gr.Blocks(title="DutchTutor AI") as demo:

        session_state = gr.State(
            value=None,
            time_to_live=3600,
            delete_callback=delete_session
        )

        gr.Markdown(
            """
            # DutchTutor AI

            Your personal AI-powered Dutch language tutor.

            Learn Dutch step by step, starting from A0.
            """
        )

        progress = gr.Markdown(
            "0 / 10 lessons completed"
        )

        start_button = gr.Button(
            "Start Lesson",
            variant="primary"
        )

        lesson_display = gr.Markdown(
            "Welcome! Click **Start Lesson** to begin."
        )

        chatbot = gr.Chatbot(
            label="DutchTutor Conversation",
            height=400
        )

        with gr.Row():

            message_input = gr.Textbox(
                placeholder="Write your answer in Dutch...",
                label="Your answer",
                scale=4
            )

            send_button = gr.Button(
                "Send",
                variant="primary",
                scale=1
            )

        next_button = gr.Button(
            "Next Lesson",
            interactive=False
        )

        start_button.click(
            fn=start_lesson,
            inputs=[session_state],
            outputs=[
                session_state,
                lesson_display,
                progress,
                chatbot,
                next_button
            ]
        )

        send_button.click(
            fn=submit_answer,
            inputs=[
                message_input,
                chatbot,
                session_state
            ],
            outputs=[
                message_input,
                chatbot,
                next_button
            ]
        )

        message_input.submit(
            fn=submit_answer,
            inputs=[
                message_input,
                chatbot,
                session_state
            ],
            outputs=[
                message_input,
                chatbot,
                next_button
            ]
        )

        next_button.click(
            fn=next_lesson,
            inputs=[session_state],
            outputs=[
                lesson_display,
                progress,
                chatbot,
                next_button
            ]
        )

    return demo
