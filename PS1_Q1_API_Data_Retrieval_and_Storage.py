import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json?q=machine+learning&limit=10"
SAMPLE = [
    {"title": "Deep Learning", "author": "Ian Goodfellow", "year": 2016},
    {"title": "Pattern Recognition and Machine Learning", "author": "Christopher Bishop", "year": 2006},
    {"title": "Hands-On Machine Learning", "author": "Aurelien Geron", "year": 2017},
]


def fetch_books():
    try:
        r = requests.get(API_URL, timeout=10)
        r.raise_for_status()
        return [
            {"title": d.get("title"),
             "author": ", ".join(d.get("author_name", ["Unknown"])),
             "year": d.get("first_publish_year")}
            for d in r.json().get("docs", [])
        ]
    except requests.RequestException as e:
        print(f"API unavailable ({e}); using sample data")
        return SAMPLE


def store_books(books, db="books.db"):
    con = sqlite3.connect(db)
    con.execute("""CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL, author TEXT, year INTEGER,
        UNIQUE(title, author))""")
    con.executemany(
        "INSERT OR IGNORE INTO books(title, author, year) VALUES (:title, :author, :year)",
        books)
    con.commit()
    return con


def display_books(con):
    for t, a, y in con.execute("SELECT title, author, year FROM books ORDER BY year"):
        print(t, a, y)


if __name__ == "__main__":
    con = store_books(fetch_books())
    display_books(con)
    con.close()
