from openai import OpenAI
from config import API_KEY,MODEL
from prompts import SYSTEM_PROMPT   
client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def ask_gpt(content):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": content}
        ])
    return response.choices[0].message.content

