import os
import gradio as gr
from dotenv import load_dotenv
from story_agent import story_agent
from agents import Runner

load_dotenv(override=True)

async def run(theme: str):
    if theme == "":
        return "Please provide the theme"
    else:
        result = await Runner.run(story_agent,  theme)
    return f"# {result.final_output.title}\n\n{result.final_output.story}"


with gr.Blocks(title="Story Creator") as ui:
    theme_box = gr.Textbox(label="Theme")
    create_button = gr.Button("Create a Story", variant="primary")
    story_output = gr.Markdown()

    create_button.click(run, inputs=theme_box, outputs=story_output)



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7861))
    ui.launch(server_name="0.0.0.0", server_port=port)