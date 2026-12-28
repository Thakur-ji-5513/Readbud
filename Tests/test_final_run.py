import unittest
from src.db import create_book,create_book_table,create_learning,create_learnings,search_one_book,search_one_book_learnings


class Test_Pipeline(unittest.TestCase):
    def test_1(self):
        create_book_table()
        create_learnings()
        create_book("My story",300, "Rudraksh","Biography" )
        created = search_one_book("my story")

        create_learning(created[0][0],"you gotta live meri jan","Live by it", 13)
        id = search_one_book("my story")[0][0]

        records_learning = search_one_book_learnings(id)[0][1:]

        self.assertEqual(records_learning,("Live by it","you gotta live meri jan",13,id))