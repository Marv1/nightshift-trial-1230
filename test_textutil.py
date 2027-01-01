import unittest

from textutil import capitalize_words, slugify


class SlugifyTest(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Bonjour Le Monde"), "bonjour-le-monde")
        self.assertEqual(slugify("déjà-vu"), "déjà-vu")
        self.assertEqual(slugify("a  b"), "a--b")
        self.assertEqual(slugify(""), "")


class CapitalizeWordsTest(unittest.TestCase):
    def test_capitalize_words(self):
        self.assertEqual(capitalize_words("bonjour le monde"), "Bonjour Le Monde")
        self.assertEqual(capitalize_words("aujourd'hui été"), "Aujourd'hui Été")
        self.assertEqual(capitalize_words("bONJOUR"), "Bonjour")
        self.assertEqual(capitalize_words(" a  b "), " A  B ")
        self.assertEqual(capitalize_words(""), "")


if __name__ == "__main__":
    unittest.main()
