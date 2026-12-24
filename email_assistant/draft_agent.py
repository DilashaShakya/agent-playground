from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)
from editor_agent import editor_agent

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = f"""
You are an email drafter. Given the user's request, write a first draft of the email.
Include a subject line and a body.
Keep the draft clear and complete, even if the wording is still rough. After writing the draft, hand off to Editor_Agent.
"""

class Draft(BaseModel):
    draft_text : str = Field(description="email draft")

draft_agent = Agent(
    name="Draft_Agent",
    instructions=INSTRUCTIONS,
    model=MODEL_NAME,
    handoffs=[editor_agent],
)