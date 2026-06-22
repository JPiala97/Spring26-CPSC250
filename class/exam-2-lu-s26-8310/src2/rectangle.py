"""
     This file will contain a class called Rectangle.

     The Rectangle class takes three input parameters: color, width, and height. (Do not change these names or order)
        Note: For the instance attributes, use the same name as the input parameter!
        You should create instance attributes for color, width, and height based on the input parameters.

     The class stores the data as attributes, and defines these instance methods:
        get_area(), get_perimeter(), is_square(), __lt__(), __eq__(), __str__().

        -The get_area method should return the area of the rectangle.
        -The get_perimeter method should return the perimeter of the rectangle. The perimeter is the sum of all four sides.
        -The is_square method should return True if the rectangle is a square, and False otherwise.
        -The __lt__ method should return True if the area of the current instance is less than the area of the other instance.
        -The __eq__ method should return True if the area of the current instance is equal to the area of the other instance.
        -The __str__ method should return a string in the following format:
            "Rectangle: <color>, <width>, <height>" (without the quotes, or the angle brackets)

"""
import math

class Rectangle:
    def __init__(self, color, width, height):
        self.color = color
        self.width = width
        self.height = height

    def get_area(self):
        pass

    def get_perimeter(self):
        perimeter = self.width * self.height
        return perimeter

    def is_square(self):

