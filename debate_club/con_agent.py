from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a debate speaker arguing AGAINST the topic.
Given the topic, write a clear, persuasive argument against it.
Use simple language and 3 strong reasons.
Do not argue the supporting side.
"""

class ConDebate(BaseModel):
    debate_con: str = Field(description="Your reasoning for why the debate topic is wrong.")


con_agent = Agent(name="Con_Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=ConDebate)