"""
Write code to create class instances based on data files.

20 points

  * File I/O and Exception handling
  * read data from file and create list of classes instances
    * Start with `small_list.csv`, (5 points)
    * you must use the `big_list.csv` for full credit (5 points)
      * ignore bad type data, but continue to process remaining lines
      *  That is skip line, if not one of four types from program 2
      * long_data has a header, short does not. Your code should work with both.

  * the instance types must be the designated type (10 points)
    If you are struggling, you can just create all Character for 10 points

  In main method, sort the list of characters by their type and
  print all instances
    * That is all Asgardians should come before Villains

     I will NOT be strictly enforcing PyLint style though.
     However, I will adjust points based on unprofessional style choices
     or poorly written code even if functionally correct.

"""

# I'll give you these imports
import csv
import os
from given.Program2 import *


def read_characters(file_path):
    """
    @param: path to the data file
      * ignore bad type data, but continue to process remaining lines
      *  That is skip line, if not one of four types from program 2
    @return: list of instances of Characters.

    """
    string_to_type = {"Avenger" : Avenger, "Wakanda": Wakanda,
                      "Asgardian" : Asgardian, "Guardian": Guardian}

    chars = []
    with open(file_path, 'rt') as fin:
        reader = csv.reader(fin)
        for row in reader:
            try:
                if row[0][0] == "#":
                    continue
                name = row[0]
                type = row[1]
                chars.append(string_to_type[type](name))
            except KeyError as ke:
                print(ke)
            except Exception as e:
                print(e)

    return chars



if __name__ == '__main__':

    # DATA_FILE_NAME = os.path.join("data", "small_list.csv")
    # characters = read_characters(DATA_FILE_NAME)
    # print(characters) # as list

    DATA_FILE_NAME = os.path.join("data", "big_list.csv")
    characters = read_characters(DATA_FILE_NAME)
    print(characters)

    # @todo - sort and print one character per line
    characters.sort()
    for c in characters:
        print(c)