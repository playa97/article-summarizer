from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend import scraper
from backend import gemini
from backend import database

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
database.init_db()


class ArticleRequest(BaseModel):
    url: str


@app.post("/articles")
def summarize_article(data: ArticleRequest):
    article = database.get_article_by_url(data.url)
    if article:
        summary = article[2]
    else:
        article_text = scraper.get_article(data.url)
        summary = gemini.generate_summary(article_text)
        database.save_article(data.url, summary, article_text)
    return {
        "summary": summary
    }
