
import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY is missing from .env")

MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

print("MODEL CONFIGURED:", MODEL)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)


def generate_text(system_prompt, user_prompt):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0.3,
        max_tokens=6000
    )

    choice = response.choices[0]

    if choice.finish_reason == "length":

        print("\nREPORT GENERATION DEBUG INFORMATION")
        print("Model used:", response.model)
        print("Finish reason:", choice.finish_reason)
        print("Token usage:", response.usage)

        raise RuntimeError(
            "The AI reached its output-token limit."
        )

    content = choice.message.content

    if not content:
        raise RuntimeError("The AI returned an empty response.")

    return content.strip()
