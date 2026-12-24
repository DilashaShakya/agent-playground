import os

import gradio as gr
from dotenv import load_dotenv
from quiz_agent import quiz_agent
from lesson_agent import lesson_agent
from checker_agent import checker_agent
from agents import Runner


load_dotenv(override=True)

async def run(topic: str):
    if topic == "":
        return "Please provide a topic", "", [], gr.update(visible=False)
    else:
        result = await Runner.run(lesson_agent, topic)
        lesson_text = result.final_output.lesson
        quiz_result = await Runner.run(quiz_agent, lesson_text)
        questions_text = "\n\n".join(
            f"{i}. {question}" for i, question in enumerate(quiz_result.final_output.questions, start=1)
        )
        return (
            f"# Lesson\n\n{lesson_text}\n\n# Quiz\n\n{questions_text}",
            lesson_text,
            quiz_result.final_output.questions,
            gr.update(visible=True),
        )


async def check(lesson: str, questions: list[str], answer1: str, answer2: str, answer3: str, answer4: str, answer5: str):
    answers = [answer1, answer2, answer3, answer4, answer5]
    question_lines = "\n".join(
        f"{i}. {question}" for i, question in enumerate(questions, start=1)
    )
    answer_lines = "\n".join(
        f"{i}. {answer}" for i, answer in enumerate(answers, start=1)
    )
    message = f"Lesson: \n{lesson}\n\nQuestions: \n{question_lines}\n\nAnswers:\n{answer_lines}"
    result = await Runner.run(checker_agent, message )
    return result.final_output.feedback

        
with gr.Blocks(title="Quiz Generator") as ui:
    topic_box = gr.Textbox(label="Topic")
    create_button = gr.Button("Create a Lesson with a Quiz", variant="primary")
    lesson_output = gr.Markdown()

    lesson_state = gr.State("")
    questions_state = gr.State([])

    with gr.Column(visible=False) as answer_panel:
        answer1 = gr.Textbox(label="Answer 1")
        answer2 = gr.Textbox(label="Answer 2")
        answer3 = gr.Textbox(label="Answer 3")
        answer4 = gr.Textbox(label="Answer 4")
        answer5 = gr.Textbox(label="Answer 5")
        check_button = gr.Button("Check answers", variant="primary")
    feedback_output = gr.Markdown()

    create_button.click(
        run,
        inputs=topic_box,
        outputs=[lesson_output, lesson_state, questions_state, answer_panel],
    )
    check_button.click(
        check,
        inputs=[lesson_state, questions_state, answer1, answer2, answer3, answer4, answer5],
        outputs=feedback_output,
    )




if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7862))
    ui.launch(server_name="0.0.0.0", server_port=port)