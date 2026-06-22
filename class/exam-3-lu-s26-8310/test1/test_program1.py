import unittest
import os
from src1 import program1
import math
import struct
import numpy as np


class TestProgram1(unittest.TestCase):

    def test_my_error(self):
        from src1.my_arithmetic_error import MyArithmeticError
        se = MyArithmeticError("test msg")
        self.assertIsInstance(se, Exception, msg="SmallOverflowError must be Exception")

    def test_my_error_msg(self):
        from src1.my_arithmetic_error import MyArithmeticError
        se = MyArithmeticError("test msg")
        self.assertIsInstance(se, Exception, msg="SmallOverflowError must be Exception")
        self.assertEqual("test msg", str(se), msg="did not handle message properly")

    def test_val_check_1(self):
        try:
            val = program1.val_check(1.0)
            self.assertIsNotNone(val, msg="must return value for valid data")
        except Exception:
            self.fail(msg="Don't raise exception for valid data")

        try:
            val = program1.val_check(3.5)
            self.fail(msg="Must raise exception for invalid data")
        except Exception:
            pass

    def test_val_check_2(self):
        try:
            val = program1.val_check(1.0)
            self.assertIsNotNone(val, msg="must return value for valid data")
        except Exception:
            self.fail(msg="Don't raise exception for valid data")

        try:
            val = program1.val_check("Ima string!")
            self.fail(msg="Must raise exception for invalid data")
        except ArithmeticError as e:
            pass
        except Exception:
            self.fail(msg="Must raise ArithmeticError for non-numeric values")

    def test_val_check_exact(self):
        try:
            val = program1.val_check(1.0)
            self.assertIsNotNone(val, msg="must return value for valid data")
        except Exception:
            self.fail(msg="Don't raise exception for valid data")

        try:
            val = program1.val_check("Ima string!")
            self.fail(msg="Must raise exception for invalid data")
        except ArithmeticError as e:
            pass
        except Exception:
            self.fail(msg="Must raise ArithmeticError for non-numeric values")

        try:
            val = program1.val_check(20000000.0)
            self.fail(msg="Must raise exception for invalid data")
        except ValueError as e:
            self.fail(msg="Must raise other than ValueError for val < 0")
        except Exception as e:
            from src1.my_arithmetic_error import MyArithmeticError
            if not isinstance(e, MyArithmeticError):
                self.fail(msg="Must raise MyArithmeticError for val > 12.0")

    def test_call_function_1(self):
        expected = ("Number is too large!", 99.1)
        self.assertEquals(expected[1], program1.call_val_check(99.1)[1])
        self.assertEquals(expected[0], program1.call_val_check(99.1)[0])

    def test_call_function_2(self):
        self.assertEqual(str(99.0), program1.call_val_check(99.0))

    def test_call_function_3(self):
        self.assertEqual("Must be a valid float", program1.call_val_check("Turkey day!"))

    def test_call_function_4(self):
        self.assertEqual("Must be a valid float", program1.call_val_check(15))


if __name__ == '__main__':
    unittest.main()
