from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")
INSTRUCTIONS = """
    You are a debate judge. You receive a topic, a PRO argument, and a CON argument.
    Decide which side made the stronger case.
    Give a short verdict, name the winner, and explain why in a few sentences.
    Judge only the arguments you received.
"""

class Judge(BaseModel):
    feedback: str = Field(description="Your reasoning on which side wins.")

judge_agent = Agent(name="Judge_Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=Judge)