import unittest
from src.db import search_all_book, search_one_book,create_book_table,create_book


class Test_search(unittest.TestCase):
    def test_1(self):
        create_book_table()
        create_book("Ikigai",genre="Life",total_pages=180)
        create_book("chikilai",genre="idk",total_pages=180)

        found = search_one_book("ikigai")
        expected = ["Ikigai", 180, None, "Life"]

        self.assertEqual(list(found[0][1:]),expected)


    def test_2(self):
        found = search_one_book("rich dad poor dad")

        self.assertEqual(found,[])

    def test_3(self):

        create_book("Ikigai2",genre="Life2",total_pages=180)
        
        found = search_one_book("ikigai")
        expected = [("Ikigai", 180, None, "Life"), ("Ikigai2", 180, None, "Life2")]

        cleaned_found = []
        for row in found:
            cleaned_found.append(row[1:])

        self.assertEqual(expected,cleaned_found)