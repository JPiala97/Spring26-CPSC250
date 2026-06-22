"""
Read element data from file, and then process list to store a mapping
from symbol to instance.

You'll need this to calculate the total atomic weight for given molecule.

Then read the molecular data file.
Start with "small", then work your way up to "full" data


You can write your class to hold molecule data in this file to save time if you want


"""

import os
import csv
from src.get_elements import load_element_data
from src.get_elements import Nonmetal
from src.get_elements import Metalloid
from src.get_elements import Metal

# You may need more imports!

class Molecule:
    __atom_lookup_symbol = None

    def __init__(self, name, symbol, atoms):
        self.name = name
        self.symbol = symbol
        self.atoms = atoms

# You can choose to create a new file or write your class to hold molecule data here


def read_molecule_data(file_path):
    """
    Load molecule data from given file path, and return a list of instances of
    new class that holds molecule data
    :param file_path: relative path to file (from top level folder!)
    :return : list of class instances
        (see README for description of required class)
    """
    molecules = []
    with open(file_path) as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        for row in csv_reader:
            if not row:
                continue
            if row[0].startswith("#"):
                print("skipping comment line")
                continue
            print(row)

        return molecules


if __name__ == '__main__':

    # Read the element data (using method from get_elements)
    # I'll get you started here
    ELEMENT_FILE_PATH = os.path.join("data", "full_elements.csv")

    # Read in the list of element data
    print(40 * "=")
    print("    Element Data")
    # @todo - print sorted data for each instance
    print(40 * "=")

    elements = load_element_data(ELEMENT_FILE_PATH)

    #for element in elements:
        #if isinstance(element, Metal):
            #print("Metal:", element)
        #elif isinstance(element, Metalloid):
            #print("Metalloid:", element)
        #elif isinstance(element, Nonmetal):
            #print("Nonmetal:", element)


    # Create a dictionary for use by molecule.  Map symbol name to instance of element data
    # Hint: You may want to store the dictionary as a class attribute to simpify code
    # @todo - fix this


    # Change this to choose which file to load
    # Using ALL_CAPS style because treated as a constant
    MOLECULE_FILE_PATH = os.path.join("data", "small_molecules.csv")
    # MOLECULE_FILE_PATH = os.path.join("data", "big_molecules.csv")
    # MOLECULE_FILE_PATH = os.path.join("data", "full_molecules.csv")

    #@todo - read in the molecule data and return list of molecule instances

    # print the data for each instance here as described in README
    print(40*"=")
    print("    Molecule Data")
    #@todo - sort and print
    print(40*"=")

    # Bonus - Save the molecule data to CSV file
