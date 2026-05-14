import unittest

from simple_math import SimpleMath


class TestSimpleMath(unittest.TestCase):
    def setUp(self):
        self.sm = SimpleMath()

    def test_square_positive(self):
        self.assertEqual(self.sm.square(2), 4)
        self.assertEqual(self.sm.square(5), 25)

    def test_square_negative(self):
        self.assertEqual(self.sm.square(-3), 9)
        self.assertEqual(self.sm.square(-1), 1)

    def test_square_zero(self):
        self.assertEqual(self.sm.square(0), 0)

    def test_cube_positive(self):
        self.assertEqual(self.sm.cube(2), 8)
        self.assertEqual(self.sm.cube(3), 27)

    def test_cube_negative(self):
        self.assertEqual(self.sm.cube(-3), -27)
        self.assertEqual(self.sm.cube(-1), -1)

    def test_cube_zero(self):
        self.assertEqual(self.sm.cube(0), 0)


if __name__ == "__main__":
    unittest.main()