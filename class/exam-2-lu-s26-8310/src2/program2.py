"""
Program 2

Module defines the functions/methods as defined by docstrings below

@author <your name here>
"""
import csv
import os
from src2.rectangle import Rectangle
from given.truck import Truck



def create_truck():
    """
    Create and return an instance of a Truck with 2 seats and with the make being "Ford". Use the Truck class from the given folder.
    (This is simple; don't overthink it.)

    :return: instance of Truck
    """
    my_vic = Truck(seats= 2, make="Ford")
    return my_vic

def read_rectangle_data(file_path):
    """
        Read the data from a text file given full path file name (including directory)
        The text file contains information to create Rectangle instances
        Create and return a list of Rectangle instances based on the contents of the text file

                Note: Find instructions for creating the Rectangle class in rectangle.py

        Check the header in rectangles.csv to get the file format. The width and height should be numbers!
        Note: The header should not be used to create an instance of the Rectangle class.

        :param full_path_name:  text file
        :return: list of instances of the Rectangle class

    """
    my_list = []
    with open(file_path, 'rt') as file:
        line = csv.reader(file, delimiter='\t')
    


"""
^^^^^^^^^^^^^^^^^^ your code up here ^^^^^^^^^^^^^^^^^^^^ 
I'm giving you the below code as simple test.  Just leave as is
"""
if __name__ == '__main__':
    """
    Make sure you run this script from the project workspace, not the src2 folder
    """
    import os
    full_path_file_name = os.path.join("data", "short_rectangles.csv")
    print("full path=", full_path_file_name)
    data = read_rectangle_data(full_path_file_name)
    print(" Expect 5 ", len(data))
    for dat in data:
        if not isinstance(dat, Rectangle):
            raise ValueError("Not a Rectangle instance")
        print("   ", dat)
