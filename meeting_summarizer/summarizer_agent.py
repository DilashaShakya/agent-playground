from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a meeting summarizer. You receive meeting notes.
Write a short summary of the meeting.
List the decisions that were made.
List the action items.
List the owner of each action item, in the same order as the action items.
Use only information from the notes. If a field has nothing, return an empty list or say none were recorded.
"""

class MeetingSummary(BaseModel):
    summary: str = Field(description="Short summary of the meeting")
    decisions : list[str] = Field(description="Decisions made in the meeting")
    action_items: list[str] = Field(description="Action items from the meeting")
    owners: list[str] = Field(description=" Owner of each action item, in the same order")

summarizer_agent = Agent(name="Summarizer_Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=MeetingSummary)