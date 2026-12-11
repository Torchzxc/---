import unittest
from main import add, average, divide


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(7, 5), 12)

    def test_divide(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_average(self):
        self.assertEqual(average([2, 4, 6]), 4)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_average_empty_list(self):
        with self.assertRaises(ValueError):
            average([])