import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def analyze_code(code):

    prompt = f"""
You are a Python debugging assistant.

Analyze this Python code and detect errors.

Code:
{code}

Return output in this format:

Explanation:
Corrected Code:
Best Practice:
"""

    completion = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return completion.choices[0].message.content