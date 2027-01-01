import unittest

from listutil import chunk


class ChunkTest(unittest.TestCase):
    def test_chunk(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])
        self.assertEqual(chunk([1, 2], 5), [[1, 2]])
        self.assertEqual(chunk([], 3), [])

    def test_invalid_size(self):
        for size in (0, -1):
            with self.subTest(size=size), self.assertRaises(ValueError):
                chunk([1, 2], size)


if __name__ == "__main__":
    unittest.main()
