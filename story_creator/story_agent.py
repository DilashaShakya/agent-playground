from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = f"""
You are a story writing professional. Given a theme provided by the user, come up with a short story with a title to the best of your performance.
"""

class StoryWriter(BaseModel):
    title: str = Field(description="The title for your story")
    story: str = Field(description="Story")


story_agent = Agent(name="Story Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=StoryWriter)