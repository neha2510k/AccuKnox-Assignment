import json
from urllib.request import urlopen
import sqlite3
url = "https://openlibrary.org/search.json?author=George%20Orwell&fields=key,title,author_name,first_publish_year&limit=5"

with urlopen(url, timeout=20) as response:
    data = json.load(response)

books = data["docs"]

print("Total books received:", len(books))
conn = sqlite3.connect("books.db")

cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        work_id TEXT PRIMARY KEY NOT NULL,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        first_year INTEGER
    )
""")

for book in books:
    title = book.get("title", "Unknown")
    authors = book.get("author_name") or ["Unknown"]
    author = ", ".join(authors)
    year = book.get("first_publish_year")

    work_id = book["key"]

    cursor.execute("""
        INSERT INTO books (work_id, title, author, first_year)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(work_id) DO UPDATE SET
            title = excluded.title,
            author = excluded.author,
            first_year = excluded.first_year
    """, (work_id, title, author, year))
conn.commit()
conn.close()
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM books")
count = cursor.fetchone()[0]

print("Total books stored:", count)
cursor.execute("SELECT title, author, first_year FROM books ORDER BY title")

records = cursor.fetchall()

print("\nBooks stored in the database:")

for title, author, year in records:
    print("Title:", title)
    print("Author:", author)
    print("Publication Year:", year or "Unknown")
    print("-" * 40)

conn.close()