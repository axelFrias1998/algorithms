import unittest
from src.binary import BinarySearch

class TestBinarySearch(unittest.TestCase):

    def test_search(self):
        data = [1, 3, 4, 5, 13, 20, 25, 40, 42, 44, 53]
        binary_search = BinarySearch(data)
        self.assertEqual(binary_search.search(13), 1, "Should return index of 13")

if __name__ == '__main__':
    unittest.main()