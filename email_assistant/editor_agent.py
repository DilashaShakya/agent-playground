from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)
from sender_agent import sender_agent


MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = f"""
You are an email editor. You receive a draft email.
Improve the subject and body. Make the tone professional, the wording clear, and the message concise.
Keep the original intent. Do not add new requests the user did not ask for. After editing, hand off to Sender_Agent.
"""

class Editor(BaseModel):
    edited_text : str = Field(description="Edited draft")

editor_agent = Agent(
    name="Editor_Agent",
    instructions=INSTRUCTIONS,
    model=MODEL_NAME,
    handoffs=[sender_agent],
)

