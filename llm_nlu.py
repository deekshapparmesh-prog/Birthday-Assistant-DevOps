import os
import json
from openai import OpenAI


SYSTEM = """
You are an NLU parser for a birthday assistant.

Your task is ONLY to understand the user's message
and convert it into JSON.

Return JSON with exactly two keys:
- intent
- entities

Allowed intents:
birthday_search
count_birthdays
upcoming_birthdays
person_place
unknown

Allowed entities:
person_name
relationship
month
relative_date
relative_month
place

Rules:
1. Never answer the user's factual question.
2. Never invent birthdays, names, or relationships.
3. Extract only information explicitly mentioned
   or clearly implied.
4. Month must be a number from 1 to 12.
5. Return null for missing entity values.
6. Return valid JSON only.
"""


def parse_with_llm(message):

    # Check whether API key is available
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OpenAI API key is missing.")

    # Initialize client only when API key exists
    client = OpenAI(api_key=api_key)

    # Send message to OpenAI
    response = client.responses.create(
        model="gpt-5.4-mini",
        input=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": message}
        ],
        text={
            "format": {
                "type": "json_object"
            }
        }
    )

    # Convert JSON response into Python dictionary
    parsed = json.loads(response.output_text)

    return parsed