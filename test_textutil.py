import unittest

from textutil import slugify


class SlugifyTest(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Bonjour Le Monde"), "bonjour-le-monde")
        self.assertEqual(slugify("déjà-vu"), "déjà-vu")
        self.assertEqual(slugify("a  b"), "a--b")
        self.assertEqual(slugify(""), "")


if __name__ == "__main__":
    unittest.main()
