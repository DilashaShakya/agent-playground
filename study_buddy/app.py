import os

import gradio as gr
from dotenv import load_dotenv
from study_agent import study_agent
from agents import Runner

load_dotenv(override=True)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;500;600&display=swap');

:root {
    --ink: #1a1a1a;
    --muted: #6b6b6b;
    --line: #e4e4e4;
    --paper: #fafafa;
    --panel: #ffffff;
}

html, body, gradio-app {
    height: 100% !important;
    margin: 0 !important;
}

.gradio-container {
    max-width: 100% !important;
    width: 100% !important;
    min-height: 100vh !important;
    height: 100vh !important;
    margin: 0 !important;
    padding: 16px 28px 20px !important;
    overflow: hidden !important;
    background: var(--paper) !important;
    font-family: "Source Sans 3", sans-serif !important;
    color: var(--ink) !important;
}

.sb-header {
    padding: 24px 0 16px;
    border-bottom: 1px solid var(--line);
    margin-bottom: 16px;
}

.sb-header h1 {
    margin: 0;
    font-size: 22px;
    font-weight: 600;
    letter-spacing: -0.02em;
}

.sb-header p {
    margin: 6px 0 0;
    color: var(--muted);
    font-size: 14px;
}

.sb-chat {
    background: var(--panel) !important;
    border: 1px solid var(--line) !important;
    flex: 1 1 auto !important;
    min-height: 0 !important;
    height: calc(100vh - 220px) !important;
    max-height: calc(100vh - 220px) !important;
    overflow: hidden !important;
}

.sb-chat .bubble-wrap,
.sb-chat .wrapper,
.sb-chat [class*="bubble-wrap"] {
    height: 100% !important;
    max-height: 100% !important;
    overflow-y: auto !important;
}

footer { display: none !important; }
"""

HEADER_HTML = """
<div class="sb-header">
    <h1>Study Buddy</h1>
    <p>Ask about a topic, then continue the conversation.</p>
</div>
"""


def message_text(content) -> str:
    if isinstance(content, list):
        parts = []
        for part in content:
            if isinstance(part, dict) and part.get("text"):
                parts.append(part["text"])
        return "".join(parts)
    return str(content or "")


def history_to_chat(history: list) -> list[dict]:
    chat = []
    for item in history or []:
        role = item.get("role")
        if role not in ("user", "assistant"):
            continue
        text = message_text(item.get("content"))
        if text:
            chat.append({"role": role, "content": text})
    return chat


async def run(message: str, history: list):
    history = history or []
    if not (message or "").strip():
        return history_to_chat(history), history, message

    next_input = history + [{"role": "user", "content": message}]
    result = await Runner.run(study_agent, next_input)
    history = result.to_input_list()
    return history_to_chat(history), history, ""


def reset_chat():
    return [], [], ""


with gr.Blocks(title="Study Buddy", fill_height=True) as ui:
    gr.HTML(HEADER_HTML)

    chatbot = gr.Chatbot(
        show_label=False,
        height="calc(100vh - 220px)",
        layout="bubble",
        elem_classes="sb-chat",
        placeholder="Ask a topic to begin.",
        buttons=["copy"],
        feedback_options=None,
        autoscroll=True,
        scale=1,
    )
    history_state = gr.State([])

    with gr.Row():
        message_box = gr.Textbox(
            show_label=False,
            placeholder="Type a message",
            scale=5,
            container=False,
        )
        send_button = gr.Button("Send", variant="primary", scale=1)

    clear_button = gr.Button("New session", variant="secondary")

    send_button.click(
        run,
        inputs=[message_box, history_state],
        outputs=[chatbot, history_state, message_box],
    )
    message_box.submit(
        run,
        inputs=[message_box, history_state],
        outputs=[chatbot, history_state, message_box],
    )
    clear_button.click(
        reset_chat,
        outputs=[chatbot, history_state, message_box],
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7865))
    ui.launch(css=CSS, server_name="0.0.0.0", server_port=port)
