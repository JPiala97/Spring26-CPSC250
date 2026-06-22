"""
Practice with lists and dictionaries


@author Your Name
@version 2025-09-12

"""
import os
import csv

class Pizza():
    def __init__(self, name,  price_size, sauce, toppings):
        self.name = name
        self.price_size = price_size
        self.sauce = sauce
        self.toppings = toppings


    def __str__(self):
        return f"{self.name}:  {self.price_size} | {self.sauce} | {self.toppings}"


def get_menu(file_path):
    """Making a Dictionary by labeling all rows and assigning Pizza instances into keys and values"""

    my_pizza = {}

    with open(file_path, 'rt', newline= '') as csvfile:
        reader = csv.reader(csvfile, delimiter=';')
        for row in reader:
            if not row:
                continue
            if row[0].startswith('#'):
                continue
            my_pizza[name] = price_size, sauce, toppings = row






    return my_pizza



""" return {} # @TODO - fix this to return dictionary of pizzas"""


def get_order(menu, name, size, sauce, toppings):
    """"@TODO - add doc string and fix this to allow default parameters"""
    # return a new Order instance
    pass

if __name__ == '__main__':

    print(30*'-')
    print("Menu")
    print("VanCosta's Pizza Selections")


    # ----------------------------
    # Do NOT change this part
    file_path = os.path.join('data', 'menu.txt')

    menu = get_menu(file_path)

    for name, pizza in menu.items():
        print(pizza)

    print(30*'-')
    print("Orders:")

    # The orders should print neatly with relevant information
    order1 = get_order(menu, 'BYO', 'L', 'tomato', ['pepperoni', 'green pepper', 'mushroom'])
    print(f"Order1: {order1}")

    order2 = get_order(menu, 'Margherita', 'L')  #  You need to fix function to allow default parameters
    print(f"Order2: {order2}")

    order3 = get_order(menu, 'Margherita', 'L', toppings=['pepperoni'])  # Add topping with $2 upcharge
    print(f"Order3: {order3}")

    # Do NOT change this part
    # ----------------------------

    # @ TODO - add at least 2 more orders of your own
