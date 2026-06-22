import unittest
import math
from src import program1


class TestProgram(unittest.TestCase):
    def setUp(self):
        self.__delta = 0.001

    # Tests for calculate_circle_area
    def test_calculate_circle_area_returns_number(self):
        result = program1.calculate_circle_area(3)
        self.assertIsInstance(
            result, (int, float), "calculate_circle_area should return a float or int"
        )

    def test_calculate_circle_area_value(self):
        expected = math.pi * 9  # pi * 3^2
        actual = program1.calculate_circle_area(3)
        self.assertAlmostEqual(expected, actual, delta=self.__delta)

    def test_calculate_circle_area_zero(self):
        expected = 0.0
        actual = program1.calculate_circle_area(0)
        self.assertAlmostEqual(expected, actual, delta=self.__delta)

    # Tests for fahrenheit_to_celsius
    def test_fahrenheit_to_celsius_returns_number(self):
        result = program1.fahrenheit_to_celsius(68)
        self.assertIsInstance(
            result, (int, float), "fahrenheit_to_celsius should return a float or int"
        )

    def test_fahrenheit_to_celsius_standard(self):
        expected = 20.0  # (68 - 32) * 5/9
        actual = program1.fahrenheit_to_celsius(68)
        self.assertAlmostEqual(expected, actual, delta=self.__delta)

    def test_fahrenheit_to_celsius_freezing(self):
        expected = 0.0  # (32 - 32) * 5/9
        actual = program1.fahrenheit_to_celsius(32)
        self.assertAlmostEqual(expected, actual, delta=self.__delta)

    # Tests for simple_interest
    def test_simple_interest_returns_number(self):
        result = program1.simple_interest(1000, 5, 3)
        self.assertIsInstance(
            result, (int, float), "simple_interest should return a float or int"
        )

    def test_simple_interest_case1(self):
        expected = 150.0  # 1000 * 5 * 3 / 100
        actual = program1.simple_interest(1000, 5, 3)
        self.assertAlmostEqual(expected, actual, delta=self.__delta)

    def test_simple_interest_case2(self):
        expected = 100.0  # 500 * 10 * 2 / 100
        actual = program1.simple_interest(500, 10, 2)
        self.assertAlmostEqual(expected, actual, delta=self.__delta)


if __name__ == "__main__":
    unittest.main()
