"""

For full credit complete read_plot_data and return three lists

Be sure to set working directory properly, so you can read the file.

Skip the header line starting with # that species the contents

"""

import csv
import os
import matplotlib.pyplot as plt

def read_plot_data(file_path):
    """
    Reads data from a CSV file and returns three lists for plotting.

    Skip any comment lines starting with #

    Args:
        file_path (str): The file path of the CSV file containing the data.

    Returns:
        A tuple containing three lists:
    """
    time, x, y = [], [], []
    with open(file_path, 'rt') as fin:
        reader = csv.reader(fin, delimiter=",")
        for line in reader:
            if line[0][0] == "#":
                continue
            # floats!!!
            time.append(float(line[0]))
            x.append(float(line[1]))
            y.append(float(line[2]))

    return time, x, y



if __name__ == '__main__':

    # Calling this short file to help you debug.
    # This one does not have a header and only 10 entries
    # time, x, y = read_plot_data(os.path.join("data", 'short_math.txt'))

    # You need to plot using this for full credit
    time, x, y = read_plot_data(os.path.join("data", 'math.txt'))
    # Need to plot here, but you might want to print to help debug
    # fig = plt.figure()
    # plt.title("Position Data (andrew.farney.22)")
    # plt.xlabel("X")
    # plt.ylabel("Y")
    # plt.plot(x, y)
    #
    # plt.show()