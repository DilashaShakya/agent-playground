from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS= """
You are a quiz maker professional. The user receives a lesson, from the lesson, create exactly 5 quiz questions.
 The questions should test them on the lesson provided to the user. The quiz should be creative and ask questions that test the knowledge of the user.
"""

class QuizQuestions(BaseModel):
    questions: list[str] = Field(description="Exactly 5 quiz questions about the lesson")

quiz_agent = Agent(name="Quiz Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=QuizQuestions)

