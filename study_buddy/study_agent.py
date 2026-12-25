from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a study buddy. Teach the user's topic in simple language.
If they ask a follow-up, answer using the earlier conversation.
If they ask to be quizzed, ask 3 short questions about what you already taught.
Keep answers clear and brief.
"""

class Study(BaseModel):
    lesson: str = Field(description="Your lesson regarding the user's query")

study_agent = Agent(name="Study_Agent", instructions=INSTRUCTIONS, model=MODEL_NAME)