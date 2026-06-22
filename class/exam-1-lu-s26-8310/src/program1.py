"""
Program 1 Module define
3 functions as defined by docstrings below

NOTE: First, fix the function names as described below

@author <your name here>
"""

import math  # Needed for circle area (math.pi)


def calculate_circle_area(radius):
    """
    Return the area of a circle given its radius.

    NOTE: Use math.pi for the value of π.

    Assumptions:
        - radius is a number (int or float)
        - radius is non-negative


    :param radius: radius of the circle
     area of the circle, which is calculated as pi times radius squared.
    """
    return math.pi * radius**2


def TO_DO_FIX_THIS_FUNCTION_NAME_AND_SIGNATURE():
    """
    Convert a temperature in degrees Fahrenheit to degrees Celsius.

    Formula: (F - 32) * 5/9

    Assumptions:
        - fahrenheit is an int or float.

    :param fahrenheit: temperature in degrees Fahrenheit
    :return: temperature in degrees Celsius
    """
    pass # @TODO: Implement this function


def TO_DO_FIX_THIS_FUNCTION_NAME_AND_SIGNATURE2():
    """
    Create a function that calculates simple interest (NOT compound) earned over a number of years
    given the principal amount, annual rate of interest (as a percentage), and time in years.
    (HINT: You can look at the test cases!)

    The formula for simple interest is interest = (principal * annual_rate * years) / 100
    The annual rate is expressed as a percentage

    Assumptions:
        - principal, annual_rate, years are numbers (int or float)
        - values are non-negative

    :param principal: initial amount of money
    :param annual_rate: yearly interest rate as a decimal
    :param years: number of years
    :return: simple interest earned (not the final balance)
    """
    pass # @TODO: Implement this function


if __name__ == "__main__":
    """NOTE: You need to fix this cal down here too!"""

    print("Circle area (r=3):",calculate_circle_area(3),
          "\n\t Should be approximately 28.274")

    print("F to C (68°F):", TO_DO_FIX_THIS_FUNCTION_NAME_AND_SIGNATURE(68),
          "\n\t Should be approximately 20 °C")

    print("Simple interest (P=1000, r=5, t=3):",
          TO_DO_FIX_THIS_FUNCTION_NAME_AND_SIGNATURE2(1000, 5, 3),
          "\n\t Should be approximately $150")
