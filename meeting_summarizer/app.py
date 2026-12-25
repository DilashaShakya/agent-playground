import os

import gradio as gr
from dotenv import load_dotenv
from summarizer_agent import summarizer_agent
from agents import Runner

load_dotenv(override=True)


def as_lines(items: list[str]) -> str:
    if not items:
        return "None recorded."
    return "\n".join(f"- {item}" for item in items)


async def run(notes: str):
    if not (notes or "").strip():
        message = "Please paste meeting notes"
        return message, "", "", ""

    result = await Runner.run(summarizer_agent, notes)
    output = result.final_output
    return (
        output.summary,
        as_lines(output.decisions),
        as_lines(output.action_items),
        as_lines(output.owners),
    )


with gr.Blocks(title="Meeting Summarizer") as ui:
    notes_box = gr.Textbox(label="Meeting notes", lines=12)
    summarize_button = gr.Button("Summarize", variant="primary")

    summary_output = gr.Markdown(label="Summary")
    decisions_output = gr.Markdown(label="Decisions")
    actions_output = gr.Markdown(label="Action items")
    owners_output = gr.Markdown(label="Owners")

    summarize_button.click(
        run,
        inputs=notes_box,
        outputs=[summary_output, decisions_output, actions_output, owners_output],
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7866))
    ui.launch(server_name="0.0.0.0", server_port=port)
