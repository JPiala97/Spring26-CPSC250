"""
Program 2

This program is based on the office items defined in the given folder.

You have been provided with a number of classes in the given folder.  These classes are used to represent office items.

Write the functions as described below.

    For full credit, you need to write one additional class.

    Write a class LaserPrinter that is derived from OfficeNonConsumable.

    Write the class in src2/laser_printer.py

    If you handle the constructors properly it only requires 4 non-blank lines of code total.
"""
from given.office_non_consumable import OfficeNonConsumable

class LaserPrinter(OfficeNonConsumable):
    def __init__(self, price, age, purchase_year, warranty_years):
        super().__init__(price, purchase_year, warranty_years)
        self.age = age