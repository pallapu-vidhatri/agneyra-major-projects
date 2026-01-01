import sqlite3

conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    password TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    amount INTEGER,
    category TEXT,
    user_id INTEGER
)
""")

cur.execute(
    "INSERT INTO users (email, password) VALUES (?, ?)",
    ("admin@gmail.com", "admin123")
)

conn.commit()
conn.close()

print("Database initialized successfully")