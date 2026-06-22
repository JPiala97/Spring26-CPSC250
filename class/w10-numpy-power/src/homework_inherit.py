"""
Homework Inherit

This program is based on the grocery items.

You have Grocery, Dairy, and Bread as defined classes in the given folder.

Dairy is-a Grocery item
Bread is-a Grocery item

Write the methods as described below.

    For full credit, you need to write 1 additional class that inherits from
    any of the classes in given folder.

    You choose the name.

    The new class needs to be in its own file in the src folder


    Write the two methods below.
    NOTE: You can write the methods without your new class if that is causing issues.


@author <your name here>
 vvvvvvvvvvv you code below here vvvvvvvvvvvvvv
"""

# I'll give you these imports
from given.grocery import Grocery
from given.dairy import Dairy
from given.bread import Bread
from fruit import Fruit


def make_grocery_list():
    """
    Create a grocery list with :
        1 dairy, 2 bread, 1 your new class
        Make up your own prices

    :return: a list of four grocery items
    """
    milk = Dairy(3.50)
    bread1 = Bread(5.25)
    bread2 = Bread(6.75)
    apple = Fruit(1.25)

    return [milk, bread1, bread2, apple]



def total_bread(grocery_list):
    """
    Given list of grocery items, return
    the total cost of Bread items
    :param grocery_list:
    :return: total cost of Bread items
    """

    cost = 0.0
    for item in grocery_list:
        if isinstance(item, Bread):
            cost += item.price
    return cost



"""
^^^^^^^^^^^^^^^^^^ your code up here ^^^^^^^^^^^^^^^^^^^^
I'm giving you the below code as simple test.  Just leave as is
"""
if __name__ == "__main__":
    groceries = make_grocery_list()
    print("grocery list (as string): ", [str(item) for item in groceries])

    print("total cost of bread = ${:.2f}".format(total_bread(groceries)))
