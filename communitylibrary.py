import sqlite3
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
author TEXT,
availability BOOLEAN)""")
connection.commit()


def add_book():
    print("You chose Add Book.")

    title = input("Enter Book Title: ")
    author = input("Enter Book Author: ")
    availability = True

    cursor.execute("""
    INSERT INTO books(title, author, availability)
    VALUES (?, ?, ?)
    """, (title, author, availability))

    connection.commit()

    print(f"{title} successfully added.")


def view_books():
    print("You chose View Books.")
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No books added.")
        return

    print("\nBooks in library:\n")
    for book in rows:
        print(f"id: {book[0]}")
        print(f"Title: {book[1]}")
        print(f"Author: {book[2]}")
        print(f"Availability: {book[3]}")
        print("________________________")




def search_book():
    print("You chose Search Book.")
    search = input("Enter book name: ")
    cursor.execute("SELECT * FROM books WHERE title =?", (search,))
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No books found")
        return
    for book in rows:
        print(f"id: {book[0]}")
        print(f"Title: {book[1]}")
        print(f"Author: {book[2]}")
        print(f"Availability: {book[3]}")
        print("________________________")



def Issue_Book():
    print("You chose Issue Book.")
    book_title = input("Enter book title: ")
    cursor.execute("SELECT * FROM books WHERE title =?", (book_title,))
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No books found")
        return
    book = rows[0]
    if book[3]:
        cursor.execute("""
        UPDATE books SET availability = ? WHERE title = ?
        """, (False, book_title))
        connection.commit()
        print(f"{book[1]} successfully issued")
    else:
        print(f"{book[1]} already issued")



def Return_Book():
    print("You chose Return Book.")
    Return_book = input("Enter book title: ")
    cursor.execute("SELECT * FROM books WHERE title =?", (Return_book,))
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No books found")
        return
    book = rows[0]
    if not book[3]:
        cursor.execute("""
        UPDATE books SET availability = ? WHERE title = ?
        """, (True, Return_book))
        connection.commit()
        print(f"{Return_book} successfully returned")
    else:
        print(f"{Return_book} already returned")


def Delete_Book():
    print("You chose Delete Book.")
    delbook = input("Enter book name: ")
    cursor.execute("SELECT * FROM books WHERE title =?", (delbook,))
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No books found")
        return
    cursor.execute("""
    DELETE FROM books WHERE title = ?""" , (delbook,))
    connection.commit()
    print(f"{delbook} successfully deleted")


def Exit_program():
         print("Thank you for using the library!")



while True:
    print("\n====== COMMUNITY LIBRARY ======")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()


    elif choice == "2":
        view_books()


    elif choice == "3":
        search_book()


    elif choice == "4":
        Issue_Book()


    elif choice == "5":
        Return_Book()

    elif choice == "6":
        Delete_Book()

    elif choice == "7":
        Exit_program()
        break
    else:
        print("Invalid choice. Please try again.")

connection.commit()
connection.close()