import unittest

from mathutil import clamp, is_even, is_odd, is_positive, sign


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


class IsPositiveTest(unittest.TestCase):
    def test_is_positive(self):
        self.assertIs(is_positive(7), True)
        self.assertIs(is_positive(0.5), True)
        self.assertIs(is_positive(0), False)
        self.assertIs(is_positive(-2.5), False)


class IsEvenTest(unittest.TestCase):
    def test_is_even(self):
        self.assertIs(is_even(4), True)
        self.assertIs(is_even(7), False)
        self.assertIs(is_even(0), True)
        self.assertIs(is_even(-2), True)
        self.assertIs(is_even(-3), False)


class IsOddTest(unittest.TestCase):
    def test_is_odd(self):
        self.assertIs(is_odd(7), True)
        self.assertIs(is_odd(4), False)
        self.assertIs(is_odd(0), False)
        self.assertIs(is_odd(-3), True)
        self.assertIs(is_odd(-2), False)


if __name__ == "__main__":
    unittest.main()
