import unittest
import sqlite3
from src.db import create_book,create_book_table

class test_create_one_book(unittest.TestCase):
    def test_1(self):
        conn = sqlite3.connect("Logs.db")
        create_book_table()

        create_book("Atomic habits", 350, "James Clear", "Self Improvement")
        expected = ["Atomic habits", 350, "James Clear", "Self Improvement"]

        rows = conn.execute("SELECT * FROM books")
        our_row = []
        for row in rows:
            if row[1] == expected[0]:
                our_row = list(row[1:])
                break

        conn.close()
        self.assertEqual(our_row,expected)

    def test_2(self):
        conn = sqlite3.connect("Logs.db")
        create_book_table()
        create_book("Way of the superior man", 270)
        expected = ["Way of the superior man", 270, None, None]
        
        rows = conn.execute("SELECT * FROM books ")
        our_row = []
        for row in rows:
            if row[1] == expected[0]:
                our_row = list(row[1:])
                break
        
        conn.close()
        self.assertEqual(expected,our_row)


    def test_3(self):
        conn = sqlite3.connect("Logs.db")
        create_book_table()
        create_book("Art of seduction", 370,genre="communiaction")
        expected = ["Art of seduction", 370, None, "communiaction"]
        
        rows = conn.execute("SELECT * FROM books ")
        our_row = []
        for row in rows:
            if row[1] == expected[0]:
                our_row = list(row[1:])
                break
        
        conn.close()
        self.assertEqual(expected,our_row)

if __name__ == '__main__':
    unittest.main()