
"""
This file will use your new class files and store data read from file!

"""


import csv
import os

from src.element import Element


def load_element_data(file_path):
    """
    Load element data from given file path, and return a list of instances of
    new class that holds data
    :param file_path: relative path to file (from top level folder!)
    :return : list of class instances
    """
    with open(file_path, 'rt') as fin:
        reader = csv.reader(fin, delimiter= ',')
        elements = []
        for line in reader:
            name, symbol, np, nn, ne, element_type = line
            elements.append(Element(symbol, name, int(np), int(nn), int(ne)))

        return elements


if __name__ == '__main__':

    # Set up your file path here !
    # I've given you the small file to start with.
    file_path = os.path.join("data", "small_elements.csv")

    element_data = load_element_data(file_path)


    # Call element_data.sort()) here if you can (required <)
    element_data.sort()   # @todo - uncomment this if you can

    # Print the data for each instance here
    pass  # @todo - fix this to print each instance


