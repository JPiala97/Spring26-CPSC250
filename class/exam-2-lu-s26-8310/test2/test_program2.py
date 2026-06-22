import unittest
from src2 import program2
from src2.rectangle import Rectangle
from given.truck import Truck
from csv import reader as c
from os.path import join as opj
import os


class TestProgram2(unittest.TestCase):
    def setUp(self):
        # Check to see if in project directory
        if os.getcwd().endswith("test2"):
            raise Exception("You must run this test from the project directory. Check your working directory!")

        self.full_path = opj("data", "rectangles.csv")
        with open(self.full_path, "rt") as fin:
            reader = c(fin, delimiter=",", lineterminator="\n")
            self.data = []
            next(reader)
            for line in reader:
                self.data.append([line[0], int(line[1]), int(line[2])])

    def test_create_truck_instance(self):
        p1 = program2.create_truck()
        self.assertIsNotNone(p1, msg="must create something")
        self.assertIsInstance(p1, Truck, msg="must create instance of Truck")

    def test_create_truck(self):
        p1 = program2.create_truck()
        self.assertEqual(p1.seats, 2, msg="seats is wrong")
        self.assertEqual(p1.make, "Ford", msg="make is wrong")

    def test_rectangle_get_area(self):
        rect = Rectangle("red", 10, 20)
        self.assertEqual(rect.get_area(), 200, msg="get_area() is wrong")

    def test_rectangle_get_perimeter(self):
        rect = Rectangle("red", 10, 20)
        self.assertEqual(rect.get_perimeter(), 60, msg="get_perimeter() is wrong")

    def test_rectangle_is_square(self):
        rect = Rectangle("red", 10, 20)
        self.assertFalse(rect.is_square(), msg="is_square() is wrong")
        rect = Rectangle("red", 10, 10)
        self.assertTrue(rect.is_square(), msg="is_square() is wrong")

    def test_rectangle_lt(self):
        rect1 = Rectangle("red", 10, 20)
        rect2 = Rectangle("red", 10, 10)
        self.assertTrue(rect2 < rect1, msg="__lt__() is wrong")
        rect2 = Rectangle("red", 10, 20)
        self.assertFalse(rect2 < rect1, msg="__lt__() is wrong")
        rect2 = Rectangle("red", 10, 30)
        self.assertFalse(rect2 < rect1, msg="__lt__() is wrong")

    def test_rectangle_eq(self):
        rect1 = Rectangle("red", 10, 20)
        rect2 = Rectangle("red", 10, 10)
        self.assertFalse(rect2 == rect1, msg="__eq__() is wrong")
        rect2 = Rectangle("red", 10, 20)
        self.assertTrue(rect2 == rect1, msg="__eq__() is wrong")
        rect2 = Rectangle("red", 10, 30)
        self.assertFalse(rect2 == rect1, msg="__eq__() is wrong")

    def test_rectangle_str(self):
        rect = Rectangle("red", 10, 20)
        self.assertEqual(str(rect), "Rectangle: red, 10, 20", msg="__str__() is wrong")
        rect = Rectangle("blue", 10, 20)
        self.assertEqual(str(rect), "Rectangle: blue, 10, 20", msg="__str__() is wrong")
        rect = Rectangle("green", 10, 20)
        self.assertEqual(str(rect), "Rectangle: green, 10, 20", msg="__str__() is wrong")

    def test_read_rectangle_data_returns_list(self):
        p2 = program2.read_rectangle_data(self.full_path)
        self.assertIsInstance(p2, list, msg="must create a list")

    def test_read_rectangle_data_returns_list_with_at_least_one_item(self):
        p2 = program2.read_rectangle_data(self.full_path)
        self.assertTrue(len(p2) > 0, msg="must create a list with at least one item")

    def test_read_rectangle_data_returns_list_of_Rectangle_instances(self):
        p2 = program2.read_rectangle_data(self.full_path)
        self.assertIsInstance(p2[0], Rectangle, msg="must create a list of Rectangle instances")

    def test_read_rectangle_data(self):
        p2 = program2.read_rectangle_data(self.full_path)
        self.assertIsNotNone(p2, msg="must create something")
        self.assertIsInstance(p2, list, msg="must create a list")
        self.assertTrue(len(p2) > 0, msg="must create a list with at least one item")
        self.assertIsInstance(p2[0], Rectangle, msg="must create a list of Rectangle instances")

        for i, item in enumerate(p2):
            self.assertEqual(item.color, self.data[i][0], msg="color is wrong")
            self.assertEqual(item.width, self.data[i][1], msg="width is wrong")
            self.assertEqual(item.height, self.data[i][2], msg="height is wrong")










if __name__ == '__main__':
    unittest.main()


