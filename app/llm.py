import os

from dotenv import load_dotenv
from google import genai

from app.prompts import QA_PROMPT


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file"
    )

client = genai.Client(
    api_key=api_key
)


def generate_answer(question, context):

    prompt = QA_PROMPT.format(
        context=context,
        question=question
    )

    interaction = client.interactions.create(
        model="gemini-3.6-flash",
        input=prompt
    )

    return interaction.output_text