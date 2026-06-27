import requests
import pymupdf4llm


def get_article(url):
    if url.startswith("file://"):
        file_path = url.removeprefix("file://")
        return pymupdf4llm.to_markdown(file_path)
    else:
        jina_url = build_jina_url(url)
        response = requests.get(jina_url)
        return response.text


def build_jina_url(url):
    url_without_protocol = (
        url
        .removeprefix("https://")
        .removeprefix("http://")
    )
    return f"https://r.jina.ai/{url_without_protocol}"
