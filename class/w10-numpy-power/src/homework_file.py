"""
Write code to create class instances based on data files.

20 points

    For 5 points, your code must handle "short_data.csv" file,
    for additional 5 points you code must work with "long_data.csv" file,

        If the price data is invalid, just replace with 0.0
        to flag it as bad data, but create the instance.

        If the type name (e.g. class name) is invalid,
        e.g. Not one of the given classes,
        then print a warning and skip the data.
        Do NOT create an instance in this case.

    If the bad data is causing you issues, or if short on time,
    then just go for the "short_data.csv" file

    For 5 points, the instances must be the correct type to match given name

    For 5 points, modify the main method to show the total cost of bread items

     I will NOT be strictly enforcing PyLint style though.
     However, I will adjust points based on unprofessional style choices
     or poorly written code even if functionally correct.

"""

# I'll give you these imports
import csv
import os

from given.grocery import Grocery
from given.dairy import Dairy
from given.bread import Bread


def read_grocery_list(file_path):
    """
    @param: path to the data file
    @return: list of instances of Grocery items.

    """

    items = []

    with open(file_path, newline='') as csvfile:
        reader = csv.reader(csvfile)

        for row in reader:
            if len(row) < 2:
                continue

            type_name = row[0].strip()
            price_str = row[1].strip()

            try:
                price = float(price_str)
            except ValueError:
                price = 0.0

            if type_name == "Grocery":
                item = Grocery(price)
            elif type_name == "Dairy":
                item = Dairy(price)
            elif type_name == "Bread":
                item = Bread(price)
            else:
                print(f"Warning: Invalid type '{type_name}', skipping.")
                continue

            items.append(item)

        return items




if __name__ == '__main__':

    DATA_FILE_NAME = os.path.join("data", "short_data.csv")
    #DATA_FILE_NAME = os.path.join("data", "long_data.csv")

    # read data from file and create instances of class as in program2
    items = read_grocery_list(DATA_FILE_NAME)

    total_bread_cost = 0.0
    for item in items:
        if isinstance(item, Bread):
            total_bread_cost += item.price


    print(f"Total number of items in list = {len(items)}")
    print(f"Total cost of bread ${total_bread_cost:.2f}")

    # I got 10 items with bread cost of $39.63 when I ran my code with short_data.csv
    # I got 4742 items with bread cost of $16898.75 when I ran my code with long_data.csv