"""
Program 1
@author <your name here>
"""
#your code below HERE
# pylint: disable=C0103

import os
import csv

def load_text(file_path):
    """
    Given a filepath of a text file, read in data into 4 lists of numbers, the first two columns are floats, the last two columns are ints.
    You should return the column headers (in the line that starts with #) as a list of strings.

    # col1:col2:col3:col4
    val1, val2, val3, val4

    :param file_path:
    :return: the four lists of data AND the column names
    """
    num_1 = []
    num_2 = []
    num_3 = []
    num_4 = []
    let_5 = []
    with open(file_path) as csvfile:
        csvreader = csv.reader(csvfile, delimiter=',')

        for row in csvreader:
            if not row:
                continue
            if len(row) < 4:
                continue
            if row[0].startswith('#'):
                first_str = str(row[0])


            first = float(row[1])
            second = float(row[2])
            third = int(row[3])
            fourth = int(row[4])


            num_1.append(first)
            num_2.append(second)
            num_3.append(third)
            num_4.append(fourth)
            let_5.append(first_str)


        return num_1, num_2, num_3, num_4



if __name__ == '__main__':
    filepath = os.path.join("data", "data_final.txt")
    print(load_text(filepath))
