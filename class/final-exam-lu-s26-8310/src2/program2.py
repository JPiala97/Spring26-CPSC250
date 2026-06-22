"""
Program 2

This program is based on the office items defined in the given folder.

You have been provided with a number of classes in the given folder.  These classes are used to represent office items.

Write the functions as described below.

    For full credit, you need to write one additional class.

    Write a class LaserPrinter that is derived from OfficeNonConsumable.

    Write the class in src2/laser_printer.py

    If you handle the constructors properly it only requires 4 non-blank lines of code total.


@author <your name here>

"""
#your code below here
import numpy as np
from given.office_item import OfficeItem
from given.office_consumable import OfficeConsumable
from given.office_non_consumable import OfficeNonConsumable
from given.pen import Pen
from given.calculator import Calculator
from given.notebook import Notebook
from given.stapler import Stapler



def prepare_office_inventory():
    """
    Create a list of office inventory items:
        include exactly one pen, one calculator, one notebook, and one stapler
        Assign prices to each item and age to non-consumable items

    :return: a list of office inventory items
    """

    inv = []

    pen = Pen(2.5)
    calculator = Calculator(10,2, 2025, 3)
    notebook = Notebook(5)
    stapler = Stapler(8,5, 2023, 1)


    inv.append(pen)
    inv.append(notebook)
    inv.append(calculator)
    inv.append(stapler)

    return inv



def calculate_consumable_costs(inventory_list):
    """
    Compute the total cost of all consumable items in the inventory list
    :param inventory_list: List of office inventory items
    :return: total cost of consumable items
    """
    call = prepare_office_inventory()
    first = int(call[0])
    second = int(call[1])
    total = first + second
    return total




def cost_of_out_of_warranty_items(inventory_list, current_year):
     """
     Compute the total cost of all non-consumable items that are out of warranty
     :param inventory_list: List of office inventory items
     :param current_year: The current year
     :return: total cost of out of warranty items
     """
    call = Calculator(OfficeNonConsumable(10,2, 2025, 3))
    stapler = Stapler(8,5, 2023, 1))


"""
^^^^^^^^^^^^^^^^^^ your code up here ^^^^^^^^^^^^^^^^^^^^ 
I'm giving you the below code as simple test.  Just leave as is
"""

if __name__ == "__main__":
    inventory = prepare_office_inventory()
    print("Inventory:", [str(item) for item in inventory])
    for inv in inventory:
        print(inv)

    inventory_total = calculate_consumable_costs(inventory)
    print(inventory_total)

    print("total cost of consumables = ${:.2f}".format(calculate_consumable_costs(inventory)))



