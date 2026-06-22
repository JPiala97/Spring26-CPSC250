"""
Program 1

Module defines the functions/methods as defined by docstrings below

@author <your name here>
"""

from src1.my_arithmetic_error import MyArithmeticError


def val_check(val):
    """
    This function checks if the "value" passed in will cause a "my_arithmetic_error"

    You must create a new class MyArithmeticError in the file my_arithmetic_error in the src1 directory.
    This class should inherit from ArithmeticError.

       -This new class should be raised if "val" is greater than 99.0, The error message should be 'Number is way too large!'
       -If the value is not a floating point number then you should raise an ArithmeticError. The error message should be "Must be a valid float"
       -return value

    :param value:
    :return: value
    """
    if val > 99:
        raise MyArithmeticError("Number is way too large!")
    if val is not float(val):
        raise MyArithmeticError("Must be a valid float number!")
    return val


def call_val_check(value):
    """
    This method calls val_check from above which checks the "value" passed in.
        If value is not  a valid number, return the message "Must be a valid float"
        If value is greater than 99.0, return ("Number is too large!", value)

    Otherwise, return the string corresponding to value

    :param func:
    :return: As described above
    """

    ## You may modify the below line with a single line of code (this added to preserve indenting)
    try:  # You may this single line as needed as long as check_values is always called!
        ### vvvvvvv DO NOT MODIFY THIS BLOCK OF CODE vvvvvvvvvvvv
        val_check(value)
        ### ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

        # You may add whatever code is necessary down here, but the above value_check function must be called first!
        if isinstance(value, int):
            return f"Must be a valid float"
        elif value > 99:
            return ("Number is too large!", value)
        else:
            value = str(value)
            return value

    except ArithmeticError:
        print("Must be a valid number")
    except TypeError:
        print("Must be a float")
    except Exception as e:
        print(e)

