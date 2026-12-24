from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a professional lesson creator. Given a user's query on a topic, create a simple, insightful lesson so the user is able to get the most and learn a lot from the topic.
Ensure you are not using complicated words and language that can confuse the user.
"""

class Lesson(BaseModel):
    lesson: str = Field(description="The lesson provided the user's query")

lesson_agent = Agent(name="Lesson Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=Lesson)