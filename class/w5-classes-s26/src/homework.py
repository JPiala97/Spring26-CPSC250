"""
Homework - Class Practice

You should write a class as described in the file car.py



@author <your name here>
 vvvvvvvvvvv you code below here vvvvvvvvvvvvvv
"""
from car_factory import create_car

from src.car import Car
import csv


def create_car_instance():
    """
    Create and return an instance of a Car,
    the Car must be Blue in color
    (This is simple; don't overthink it.)

    :return: instance of Car
    """
    return Car("Ford", "F150", 2017, "Blue")



def read_cars(full_path_file_name):
    """
    Read the data from csv file given full path file name (including directory)
    Return a list of Car instances

    :param full_path_name:  csv file
    :return: list of instances of the Car class

    """
    car_list = []
    with open(full_path_file_name, 'rt') as csvfile:
        for row in csv.reader(csvfile):
            year = int(row[0])
            make = row[1]
            model = row[2]
            color = row[3]
            a = Car(make, model, year, color)
            car_list.append(a)

    return car_list



"""
^^^^^^^^^^^^^^^^^^ your code up here ^^^^^^^^^^^^^^^^^^^^
I'm giving you the below code as simple test.  Just leave as is
"""
if __name__ == '__main__':
    """
    Make sure you run this script from the project workspace, not the src1 folder
    """
    import os
    full_path_file_name = os.path.join("data", "small_cars.csv")
    print("full path=", full_path_file_name)
    data = read_cars(full_path_file_name)
    print(" Expect 10 ", len(data))
    for dat in data:
        if not isinstance(dat, Car):
            raise ValueError("Not a Car instance")
        print("   ", dat)

