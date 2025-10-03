import sys
import ollama
import requests
from bs4 import BeautifulSoup
from IPython.display import Markdown, display



OLLAMA_API = "http://localhost:11434/v1/chat"
HEADERS = {"Content-Type": "application/json"}
MODEL = "llama3.2"


class Website:
    """
    A utility class for scraping and summarizing website content using a language model.
    """

    url: str
    title: str
    text: str

    def __init__(self, url):
        """
        Create this Website object by scraping the content from the given URL using BeautifulSoup.
        """
        self.url = url
        response = requests.get(url, verify=False)
        soup = BeautifulSoup(response.content, "html.parser")
        self.title = soup.title.string if soup.title else "No Title Found"

        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        self.text = soup.body.get_text(separator="\n", strip=True)
        
ed = Website("https://cnn.com")
# print(f"Title: {ed.title}")
# print(f"Content: {ed.text[:500]}...")  # Print the first 500 characters of the text
# print(ed.text)

system_prompt = """
You are an assistant that helps summarize and analyze the content of a website.

ignoring any irrelevant information or navigation links.
"""

def user_prompt_for(website):
    user_prompt = f"You are looking at a website with the title: '{website.title}'.\n"
    user_prompt += f"Here is the content of the website:\n{website.text}\n"
    user_prompt += "Please provide a concise summary and analysis of the content discussed on this page."
    return user_prompt

def messages_for(website):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_for(website)},
    ]

def summarize(url):
    website = Website(url)
    messages = messages_for(website)
    response = ollama.chat(model=MODEL, messages=messages)
    return response['message']['content'] 

# summarize("https://cnn.com")

print(("\n\n"))
print("Jaya Shree Ram")
print(("\n\n"))


def display_summary(url):
    summary = summarize(url)
    if 'ipykernel' in sys.modules:
        display(Markdown(summary))
    else:
        print(summary)
    # display(Markdown(f"### Summary for {url}\n\n{summary}"))


display_summary("https://edwarddonner.com")