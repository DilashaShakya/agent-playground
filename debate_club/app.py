import asyncio
import os

import gradio as gr
from dotenv import load_dotenv
from pro_agent import pro_agent
from con_agent import con_agent
from judge_agent import judge_agent
from agents import Runner

load_dotenv(override=True)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Libre+Baskerville:wght@400;700&family=Source+Sans+3:wght@400;500;600&display=swap');

:root {
    --ink: #1c1c1c;
    --muted: #5c5c5c;
    --line: #d8d4cc;
    --paper: #f7f5f1;
    --panel: #ffffff;
    --for: #1f3d32;
    --against: #4a2c2a;
}

.gradio-container {
    max-width: 980px !important;
    margin: 0 auto !important;
    background: var(--paper) !important;
    font-family: "Source Sans 3", sans-serif !important;
    color: var(--ink) !important;
}

.dc-header {
    padding: 28px 4px 8px;
    border-bottom: 1px solid var(--line);
    margin-bottom: 22px;
}

.dc-kicker {
    margin: 0 0 8px;
    font-size: 12px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--muted);
}

.dc-header h1 {
    margin: 0;
    font-family: "Libre Baskerville", serif;
    font-size: 34px;
    font-weight: 700;
    color: var(--ink);
}

.dc-lede {
    margin: 10px 0 0;
    color: var(--muted);
    font-size: 16px;
}

.dc-side {
    background: var(--panel);
    border: 1px solid var(--line);
    min-height: 280px;
    padding: 8px 6px 12px;
}

.dc-side-label {
    margin: 8px 12px 0;
    font-size: 12px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    font-weight: 600;
}

.dc-side-for .dc-side-label { color: var(--for); }
.dc-side-against .dc-side-label { color: var(--against); }

.dc-verdict {
    margin-top: 16px;
    background: var(--panel);
    border: 1px solid var(--line);
    border-top: 3px solid var(--ink);
    padding: 8px 6px 12px;
}

.dc-verdict-label {
    margin: 8px 12px 0;
    font-size: 12px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    font-weight: 600;
    color: var(--ink);
}

footer { display: none !important; }
"""

HEADER_HTML = """
<div class="dc-header">
    <p class="dc-kicker">Debate Club</p>
    <h1>Two sides. One verdict.</h1>
    <p class="dc-lede">Enter a motion. The For and Against speakers argue at the same time, then the judge decides.</p>
</div>
"""


async def run(topic: str):
    if not (topic or "").strip():
        return "Please provide the topic.", "", ""

    pro_result, con_result = await asyncio.gather(
        Runner.run(pro_agent, topic),
        Runner.run(con_agent, topic),
    )
    pro_text = pro_result.final_output.debate_pro
    con_text = con_result.final_output.debate_con
    message = f"Topic: {topic}\n\nPRO:\n{pro_text}\n\nCON:\n{con_text}"
    judge_result = await Runner.run(judge_agent, message)
    return pro_text, con_text, judge_result.final_output.feedback


with gr.Blocks(title="Debate Club") as ui:
    gr.HTML(HEADER_HTML)

    with gr.Row():
        topic_box = gr.Textbox(
            label="Motion",
            placeholder="Should cities ban cars from downtown?",
            scale=5,
        )
        debate_button = gr.Button("Open debate", variant="primary", scale=1)

    with gr.Row():
        with gr.Column(elem_classes=["dc-side", "dc-side-for"]):
            gr.HTML('<p class="dc-side-label">For</p>')
            pro_output = gr.Markdown()
        with gr.Column(elem_classes=["dc-side", "dc-side-against"]):
            gr.HTML('<p class="dc-side-label">Against</p>')
            con_output = gr.Markdown()

    with gr.Column(elem_classes="dc-verdict"):
        gr.HTML('<p class="dc-verdict-label">Verdict</p>')
        verdict_output = gr.Markdown()

    debate_button.click(
        run,
        inputs=topic_box,
        outputs=[pro_output, con_output, verdict_output],
    )
    topic_box.submit(
        run,
        inputs=topic_box,
        outputs=[pro_output, con_output, verdict_output],
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7864))
    ui.launch(css=CSS, server_name="0.0.0.0", server_port=port)
