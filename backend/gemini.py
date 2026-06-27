from google import genai
import os
from backend import prompts


def generate_summary(article_text):
    client = genai.Client(api_key=os.getenv("API_KEY"))
    prompt = f"{prompts.ver_2}\n{article_text}"
    response = client.models.generate_content(
        model="gemini-flash-lite-latest",
        contents=prompt,
        config = {"temperature": 0.65}
    )
    return response.text
