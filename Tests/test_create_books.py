import unittest
import sqlite3
from src.db import create_book_table,create_book

class test_create_books(unittest.TestCase):
    def test_create(self):
        create_book_table();
        conn = sqlite3.connect("Logs.db")
        rows = conn.execute("""
                PRAGMA table_info(books)
            """)
        
        in_table=[]
        for row in rows:
            in_table.append(row[1])

        expected = ["id","title","total_pages","author","genre"]
        self.assertEqual(in_table,expected)
        conn.close()

    

if __name__ == '__main__':
    unittest.main()