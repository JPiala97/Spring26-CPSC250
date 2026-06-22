
"""
This file works as given, but we need to change it to make the
separate_types.py work in the given folder

"""

import csv
import os

from given.element import Element

# You may add code here if needed


# Change this to choose which file to load
# Using ALL_CAPS style because treated as a constant
ELEMENT_FILE_PATH = os.path.join("data", "small_elements.csv")
#ELEMENT_FILE_PATH = os.path.join("data", "big_elements.csv")
#ELEMENT_FILE_PATH = os.path.join("data", "full_elements.csv")

class Metal(Element):
    def __init__(self, name, symbol, np, nn, ne):
        Element.__init__(self, name, symbol, np, nn, ne)
        self.name = "Metal"

class Metalloid(Element):
    def __init__(self, name, symbol, np, nn, ne):
        Element.__init__(self, name, symbol, np, nn, ne)
        self.name = "Metalloid"

class Nonmetal(Element):
    def __init__(self, name, symbol, np, nn, ne):
        Element.__init__(self, name, symbol, np, nn, ne)
        self.name = "Nonmetal"

def load_element_data(file_path):
    """
    Load element data from given file path, and return a list of instances of
    new class that holds data

    Most of given code works, but you might want to change what you append to list
    
    :param file_path: relative path to file (from top level folder!)
    :return : list of class instances
    """

    with open(file_path, 'rt') as fin:
        reader = csv.reader(fin, delimiter=',')
        elements = []
        for line in reader:
            name, symbol, np, nn, ne, element_type = line
            """make a conditional here"""
            if element_type == "Metal":
                elements.append(Metal(name, symbol, float(np), float(nn), float(ne)))
            elif element_type == "Metalloid":
                elements.append(Metalloid(name, symbol, float(np), float(nn), float(ne)))
            elif element_type == "Nonmetal":
                elements.append(Nonmetal(name, symbol, float(np), float(nn), float(ne)))

        return elements

def get_metals(element_list):
    """
    Return list of only metals
    @param element_list: list of element instances
    @return : list of only metal instances
    """
    metal = []
    for element in element_list:
        if isinstance(element, Metal):
            metal.append(element)
    return metal

def get_nonmetals(element_list):
    """
    Return list of only metals
    @param element_list: list of element instances
    @return : list of only metal instances
    """
    nonmetal = []
    for element in element_list:
        if isinstance(element, Nonmetal):
            nonmetal.append(element)
    return nonmetal


def get_metalloids(element_list):
    """
    Return list of only metals
    @param element_list: list of element instances
    @return : list of only metal instances
    """
    metalloids = []
    for element in element_list:
        if isinstance(element, Metalloid):
            metalloids.append(element)
    return metalloids


if __name__ == '__main__':
    # No need to change below here
    # Just given for basic testing

    element_data = load_element_data(ELEMENT_FILE_PATH)

    # Call element_data.sort())
    element_data.sort()

    # Print the data for each instance here
    for element in element_data:
        print(element)


