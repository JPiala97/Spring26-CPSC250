"""
Program 1

Write functions as defined by docstrings below

@author Jasper Piala
"""
import os
import csv
import matplotlib.pyplot as plt

def write_file(file_path):
    """
    Given a valid filepath write "Go CNU Captains!" to the file. Return the number of characters written to the file.

    :param file_path:
    :return: number of characters written to the file
    """
    my_str = 'Go CNU Captains!'
    with open(file_path, 'wt') as file:
        line = csv.writer(file, delimiter='\t')
        line.writerow([my_str])
    return len(my_str)









def read_physics_data(file_path):
    """
    Given a valid filepath read a text file.
    The text file contains 3 columns of data separated by a vertical bar "|" character.

    You should return 3 lists of these values and the values should be floating point numbers.
      Note: You are not allowed to use any library other than csv or os for this task. (You can read in files without using csv module as well)

    :param file_path:
    :return: a tuple containing a list for each column of data
    """
    data_1 = []
    data_2 = []
    data_3 = []
    with open(file_path, 'rt') as file:
        reader = csv.reader(file, delimiter='|')
        for row in reader:
            data_1.append(float(row[0]))
            data_2.append(float(row[1]))
            data_3.append(float(row[2]))

    return data_1, data_2, data_3




def plot_data(x, y):
    """
    Given two lists of floats, plot the data using matplotlib.
        - Plot the x and y values. You should see something familiar.

    The title should be "Go CNU Captains! (first.last.yy)"
    The x axis label should be "Logo x"
    The y axis label should be "Logo y"

    Save the image to the data folder and upload to scholar (no screenshots).

    :param x:
    :param y:
    :return:
    """
    fig = plt.figure()
    plt.plot(x, label='Logo x')
    plt.plot(y, label='Logo y')
    plt.title('Go CNU Captains! (jasper.piala.24)')
    plt.xlabel('Logo x')
    plt.ylabel('Logo y')
    plt.legend()
    plt.show()
    return plt.show()


if __name__ == '__main__':
    # Write your own test code here or use what I have provided:

    # Write a file
    import os
    print(write_file(os.path.join("data", "test_file.txt")))

    # Planks_law_data
    file_path = os.path.join("data", "physics_data.txt")
    x, y1, y2 = read_physics_data(file_path)
    print(x[:5])
    print(y1[:5])
    print(y2[:5])

    cnu_x = [0.0, 0.5, 0.5, 0.2069169753910831, 0.0, 0.2547760344687423, 0.75, 0.75, 0.460514243905838, 0.2547818411975797, 0.5107598685356591, 1.0, 1.0, 0.5107656752644965]
    cnu_y = [0.0, 1.0, 0.587389333426241, 0.0, 0.0, 0.0, 1.0, 0.5898204172328227, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0]
    print("This should create your plot")
    plot_data(cnu_x, cnu_y)
