import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS teachers(
        id      INTEGER PRIMARY KEY AUTOINCREMENT,
        name    TEXT NOT NULL,
        subject TEXT NOT NULL
        )
""")
conn.commit()

teacher_1 = ("Rose", "Math")
cursor.execute("""
        INSERT INTO teachers (name, subject) VALUES (?, ?)""", teacher_1)
conn.commit()

teacher_many = [
    ("Mike", "History"),
    ("Mary", "Biology"),
    ("Tom",  "Physics")
]
cursor.executemany("""
        INSERT INTO teachers (name, subject) VALUES (?, ?)""", teacher_many)
conn.commit()

cursor.execute("""
        SELECT * FROM teachers""")
all_infos = cursor.fetchall()

cursor.execute("""
        SELECT name FROM teachers""")
names = cursor.fetchall()

cursor.execute("""
        SELECT * FROM teachers WHERE subject = ?""", ("Physics",))
subject_1 = cursor.fetchall()

cursor.execute("""
        UPDATE teachers SET subject = ? WHERE name = ?""", ("Chemistry", "Mary"))
conn.commit()

cursor.execute("""
        DELETE FROM teachers WHERE name = ?""", ("Rose",))
conn.commit()


cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
        id      INTEGER PRIMARY KEY AUTOINCREMENT,
        title   TEXT NOT NULL,
        author  TEXT NOT NULL
        )
""")
conn.commit()

books_1 = ("Python Basics", "Alice")
cursor.execute("""
        INSERT INTO books (title, author) VALUES (?, ?)""", books_1)
conn.commit()

books_many = [
    ("SQL Guide", "Michael"),
    ("C++ Start", "Nick"),
    ("DL Basics", "Nelson")
]
cursor.executemany("""
        INSERT INTO books (title, author) VALUES (?, ?)""", books_many)
conn.commit()

cursor.execute("""
        SELECT * FROM books""")
all_books = cursor.fetchall()

cursor.execute("""
        SELECT title FROM books""")
titles = cursor.fetchall()

cursor.execute("""
        SELECT title FROM books WHERE author = ?""", ("Nelson",))
title_1 = cursor.fetchall()

cursor.execute("""
        UPDATE books SET author = ? WHERE title = ?""", ("Jaime", "SQL Guide"))
conn.commit()

cursor.execute("""
        DELETE FROM books WHERE title = ?""", ("C++ Start",))
conn.commit()

cursor.execute("""
        SELECT author, COUNT(*)
        FROM books
        GROUP BY author
""")
count = cursor.fetchall()

cursor.execute("""
        SELECT * FROM books ORDER BY author ASC""")
order = cursor.fetchall()

cursor.close()
conn.close()