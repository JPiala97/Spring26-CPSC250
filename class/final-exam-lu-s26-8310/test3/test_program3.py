import unittest
from src3 import program3


class TestProgram3(unittest.TestCase):

    def test_call_function_exact(self):
        self.assertEqual(program3.call_function(1), "1")
        self.assertEqual(program3.call_function(0), "Value must be greater than 0")
        self.assertEqual(program3.call_function(-1), "Value must be greater than 0")

    def test_call_function_returns_string(self):
        self.assertEqual(program3.call_function(1), "1",
                         msg="Function did not return string when passing in 1, should return '1'")

    def test_call_function_catches_exception(self):
        self.assertEqual(program3.call_function(-1),
                         "Value must be greater than 0",
                         msg="Function did not catch exception or did not return message from exception")


if __name__ == '__main__':
    unittest.main()