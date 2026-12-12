import sqlite3
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute(""" 
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    availability BOOLEAN
)
""")

connection.commit()
