
from website import Website
from link_selector import select_links
from llm import ask_gpt
from urllib.parse import urljoin

def generate_brochure(url):
    website=Website(url)
    selected=select_links(website.links)
    all_text=""
    for link in selected.split("\n"):
        link = link.strip()

        if link.startswith("/"):
            full_url = urljoin(url, link)

            page = Website(full_url)

            all_text += page.text[:1000]
            all_text += "\n\n"

            if len(all_text) >= 5000:
                all_text = all_text[:5000]
                break

    brochure = ask_gpt(all_text)

    return brochure
