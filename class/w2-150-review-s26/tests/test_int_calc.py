import unittest

from src import int_calc

class TestIntCalc(unittest.TestCase):
    """
        Test Class for int_calc.py
    """

    def test_int_calc_1(self):
        self.assertEqual(100001, int_calc.int_calc(1))

    def test_int_calc_2(self):
        self.assertEqual(1002, int_calc.int_calc(2))

    def test_int_calc_3(self):
        self.assertEqual(100120, int_calc.int_calc(5))


    # Do we have enough tests?


if __name__ == '__main__':
    unittest.main()
