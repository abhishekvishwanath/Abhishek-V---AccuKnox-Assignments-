import sqlite3
import requests

API_URL = "https://raw.githubusercontent.com/abhishekvishwanath/Abhishek-V---AccuKnox-Assignments-/main/data/books.json"


def fetch_books():
    try:
        r = requests.get(API_URL, timeout=10)
        r.raise_for_status()
        return r.json()
    except (requests.RequestException, ValueError) as e:
        raise SystemExit(f"Could not fetch books from {API_URL}: {e}")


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
