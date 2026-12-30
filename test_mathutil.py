import unittest

from mathutil import clamp, sign


class ClampTest(unittest.TestCase):
    def test_clamp(self):
        self.assertEqual(clamp(5, 0, 3), 3)
        self.assertEqual(clamp(-1, 0, 3), 0)
        self.assertEqual(clamp(2, 0, 3), 2)


class SignTest(unittest.TestCase):
    def test_sign(self):
        self.assertEqual(sign(-2.5), -1)
        self.assertEqual(sign(0), 0)
        self.assertEqual(sign(7), 1)


if __name__ == "__main__":
    unittest.main()
