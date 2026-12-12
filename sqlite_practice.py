import sqlite3
connection = sqlite3.connect("library.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
id INTEGER PRIMARY KEY,
title TEXT,
author TEXT,
availability BOOLEAN)""")
connection.commit()

cursor.execute("""
INSERT INTO books(title, author, availability)
VALUES (?,?,?)""", ('atomic','prathmesh','1'))
connection.commit()

cursor.execute("SELECT * FROM books")
rows = cursor.fetchall()
print(rows)
connection.close()