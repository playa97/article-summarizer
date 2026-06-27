import sqlite3


def init_db():
    connection = sqlite3.connect("backend/articles.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY,
            url TEXT,
            summary TEXT,
            full_text TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_article(url, summary, article_text):
    connection = sqlite3.connect("backend/articles.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO articles (
            url,
            summary,
            full_text
        )
        VALUES (?, ?, ?)
    """, (
        url,
        summary,
        article_text
    ))

    connection.commit()
    connection.close()


def get_article_by_url(url):
    connection = sqlite3.connect("backend/articles.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM articles
        WHERE url = ?
    """, (url,))

    article = cursor.fetchone()
    connection.close()
    return article