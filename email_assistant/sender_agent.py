from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are an email sender. You receive the edited email.
Present the final subject and body as the email that is ready to send.
Do not rewrite it again unless a small fix is needed.
End with a short confirmation that the email is ready.
"""

class Sender(BaseModel):
    email : str = Field(description="Email to Send")

sender_agent = Agent(name="Sender_Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=Sender)

