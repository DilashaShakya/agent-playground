import os

import gradio as gr
from dotenv import load_dotenv
from draft_agent import draft_agent
from editor_agent import editor_agent
from sender_agent import sender_agent
from agents import Runner

load_dotenv(override=True)

async def run(request: str):
    if request == "":
        return "Please provide more information to proceed."
    else:
        result = await Runner.run(draft_agent, request)
        return result.final_output.email


with gr.Blocks(title="Email Assistant") as ui:
    request_box = gr.Textbox(label="Email request")
    create_button = gr.Button("Create email", variant="primary")
    email_output = gr.Markdown()

    create_button.click(run, inputs=request_box, outputs=email_output)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7863))
    ui.launch(server_name="0.0.0.0", server_port=port)

        

