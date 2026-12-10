import unittest
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.main import multiply, divide


class TestMultiplyFunction(unittest.TestCase):

    def test_multiply_positive_numbers(self):
        result = multiply(2, 3)
        self.assertEqual(result, 6)

    def test_multiply_negative_numbers(self):
        result = multiply(-2, -3)
        self.assertEqual(result, 6)

class TestDivideFunction(unittest.TestCase):

    def test_divide_positive_numbers(self):
        result = divide(6, 2)
        self.assertEqual(result, 3)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(6, 0)


if __name__ == "__main__":
    unittest.main()