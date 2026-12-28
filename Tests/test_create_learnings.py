import unittest
import sqlite3
from src.db import create_learnings

class Test_learning_table(unittest.TestCase):
    def test_1(self):
        create_learnings()
        conn = sqlite3.connect("Logs.db")
        structure = conn.execute("""
                                    PRAGMA table_info(learnings)
                                """).fetchall()

        conn.close()
        col_name = []
        for col in structure:
            col_name.append(col[1])
        self.assertEqual(col_name,["id","title","description","page","book_id"])