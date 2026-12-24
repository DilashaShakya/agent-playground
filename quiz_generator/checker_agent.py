from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS= """
You are a quiz checker. You receive a lesson, 5 quiz questions, and the user's 5 answers.
Grade each answer using only the lesson. Do not use outside knowledge.
For each question, say whether the answer is correct or incorrect, and give a short explanation.
If an answer is blank, mark it incorrect.
At the end, give the score out of 5.
"""

class CheckAnswers(BaseModel):
    feedback: str = Field(description=" Feedback for the quiz")

checker_agent = Agent(name="Checker Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=CheckAnswers)
