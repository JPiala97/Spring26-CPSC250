

"""
while True:
    num_str = input("Enter a number: ")

    try:
        num_int = int(num_str)
        print(f"You entered: {num_int}")
        break

    except ValueError:
        print("Invalid input, please enter a number")

"""

"""
def divide(num1, num2):

    try:
        result = num1/num2
        print(f"{num1} / {num2} = {result}")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except TypeError:
        print("Invalid input, please enter a number")

if __name__ == "__main__":
    a = float(input("Enter a number: "))
    b = float(input("Enter another number: "))

    divide(a, b)
"""

import math

class NegativeNumberException(Exception):
    def __init__(self, value):
        self.value = value


    def __str__(self):
        return f"Negative Value: {self.value}"

def sqrt(x):
    if x < 0:
        raise NegativeNumberException(x)
    else:
        return math.sqrt(x)

if __name__ == "__main__":

    try:
        print(sqrt(2))
        print(sqrt(3))
        print(sqrt(9))
        print(sqrt(-3))

    except NegativeNumberException as e:
        print(e)



