# Placeholder for shopping script

# Start by writing your initial concept design in comments here!
# commit this design document before starting to code
"""I will write separate functions for inflation, reading, and writing files
I will start w/ a with statement to open the files in each function and ensure I dont have to manually close it
I will then start scripting each functions one at a time"""

# Next create your function stubs, and required main method in this script

import os, csv

"""Added an empty __init__.py file in order to debug 'FileNotFoundError: [Errno 2] No such file or directory: 'data\\FoodLions.txt'"""

"""I added another .txt file and renamed it to 'FoodLions.txt' with an 's' in order to play with the outputs"""

"""I deleted the src in edit configurations and that seems to have the write_list function working"""

def harris_teeter(file_path):
    """Writes over the file for display to output
    Open file w/ a with statement to open"""
    "Debugging Error"
    """Redoing code and not including csv file calls"""
    data_stock = []
    with open(file_path, 'a') as file:
        item, price = file.readline().strip().split(',')

    return data_stock

def food_lion(file_path):
    pass

def read_list(file_path):
    """This will open up files in order to read"""
    """redoing code to not include csv file calls"""
    """Finally able to open the file by deleting src!!!!!
    and now I am able to open the file_path list with no errors"""


    with open(file_path, 'rt') as file:
    #line.strip() removes '\n' from each line in the list output
    #line.split(',') puts each line in the list inside a [ ] without commas ex: ['Life Cereal $4.23']
    #line.split() puts commas in between strings of a line ex: ['Life', 'cereal', '$4.23']

        store_stock = {}
        for line in file:
            line = line.strip()
            line_split = line.split(',')
            print(line)
            if len(line_split) < 2:
                continue                     #Forces the function to read only two items in a tuple of the dict

            item = line_split[0].strip().lower()
            price = float(line_split[1].strip())
            store_stock[item] = price


    return store_stock

    #Need to add a return to this function...



def inflation_adjust(price):
    """Multiplying prices by 1.26 for inflation"""

    pass

if __name__ == "__main__":
    #added an import os in main to see if that will fix the 'FileNotFoundError'
    file_path1= os.path.join("data", "FoodLion.txt")
    print("path:", file_path1)

    print('')
    print(65 * '-')
    print('')

    file_path2 = os.path.join("data", "HarrisTeeter.txt")
    print("path:", file_path2)


    print('')
    print(65 * '-')
    print('Food Lion Grocery List')
    print('')

    groc_list1 = read_list(file_path1)
    print(groc_list1)

    print('')
    print(65*'-')
    print('Harris Teeter Grocery List')
    print('')

    groc_list2 = read_list(file_path2)
    print(groc_list2)
