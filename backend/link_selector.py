from llm import client
from config import MODEL
from prompts import LINK_SELECTION_PROMPT
def select_links(links):
    links_text = "\n".join(links)
    messages = [
        {"role": "system", "content": LINK_SELECTION_PROMPT},
        {"role": "user", "content": links_text}
    ]
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )
    return response.choices[0].message.content