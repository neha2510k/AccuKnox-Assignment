import csv
import sqlite3
import re
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")
with open("data/users.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = (row.get("name") or "").strip()
        email = (row.get("email") or "").strip().lower()

        if not name or not email:
            print("Skipped: Missing name or email")
            continue

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            print("Skipped: Invalid email format")
            continue

        cursor.execute("""
            INSERT INTO users (name, email)
            VALUES (?, ?)
            ON CONFLICT(email) DO NOTHING
        """, (name, email))

        if cursor.rowcount == 0:
            print("Duplicate skipped:", email)
        else:
            print("Inserted:", name)
conn.commit()

cursor.execute("SELECT * FROM users")
records = cursor.fetchall()

print("\nUsers stored in database:")

for record in records:
    print(record)

print("\nTotal users stored:", len(records))

conn.close()