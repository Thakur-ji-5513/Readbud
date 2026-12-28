import sqlite3

def get_connection():
    conn = sqlite3.connect("Logs.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def create_book_table():
    conn = get_connection();

    conn.execute("""CREATE TABLE IF NOT EXISTS books(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    total_pages INTEGER NOT NULL,
                    author TEXT,
                    genre TEXT
                    )""")
    conn.commit();
    conn.close();


def create_book(title,total_pages,author=None,genre=None):
    conn = get_connection()

    conn.execute("""
                    INSERT INTO books    
                    (title,total_pages,author,genre)
                    VALUES (?,?,?,?)
                """, 
                (title,total_pages,author,genre))

    conn.commit()
    conn.close()


def search_one_book(title):
    conn = get_connection()

    records = conn.execute("""
                SELECT * FROM books 
                WHERE title LIKE ?
                """,('%' + title + '%',)).fetchall()

    conn.close()
    return records

def search_all_book():
    conn = get_connection()

    records = conn.execute(
            """
                SELECT * FROM books
            """
            ).fetchall()

    conn.close()
    return records




##          Learnings db

def create_learnings():
    conn = get_connection()

    conn.execute("""
                    CREATE TABLE IF NOT EXISTS learnings(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    description TEXT NOT NULL,
                    page INTEGER,
                    book_id INTEGER NOT NULL,

                    
                    FOREIGN KEY(book_id)
                        REFERENCES books(id)  
                        ON DELETE CASCADE 
                    )
                """)

    conn.commit()
    conn.close()

def create_learning(book_id,description,title= "No Title", page = 0 ):
    conn = get_connection()

    conn.execute("""
                INSERT INTO learnings
                (title,description,page,book_id)
                VALUES (?,?,?,?)
                """, (title,description,page,book_id))
    conn.commit()
    conn.close()


def search_all_learning():
    conn = get_connection()
    records = conn.execute("""
                            SELECT * FROM learnings
                            """).fetchall()

    conn.close()
    return records

def search_one_book_learnings(book_id):
    conn = get_connection()

    records = conn.execute("""
                            SELECT * FROM learnings 
                            WHERE book_id = ?
                            """, (book_id,)).fetchall()

    conn.close()
    return records


def delete_learning(learning_id):
    conn = get_connection()
    to_be_deleted = conn.execute("""
                    SELECT * FROM learnings WHERE id = ?
                    """,(learning_id,)).fetchall()
    
    if (not to_be_deleted ):
        conn.close()
        return []

    conn.execute("""
                DELETE FROM learnings 
                WHERE id = ?
                """, (learning_id,))
    conn.commit()
    conn.close()
    return to_be_deleted

def delete_book(book_id):
    conn = get_connection()
    conn.execute("""
                    DELETE FROM books
                    WHERE id = ?
                    """, (book_id,))
    conn.commit()
    conn.close()
