"""
Homework in Complexity calculations and plotting.

"Complexity" of algorithms is a big part of computer science.
As the number of elements gets "large", some algorithms that are
overly complex may take too long.

You'll study complexity in advanced classes, but let's practice
file I/O and plotting and visualize the complexity values here.


For range of 1 to 30 (inclusive),
calculate

i, i*i, i**3, math.pow(2, i), math.log(i), math.log(i)*i

These are the
"linear, quadratic, cubic, exponential, logarithmic, and i*log(i)"
values


1) Write this data to a file in data folder
2) Read data back in and return values
3) Plot several ways as shown in lecture slides.

For some plots, you'll need to only plot a subset of data to keep in reasonable
range.


"""
import csv
import math
import os
import sys
import matplotlib.pyplot as plt


def write_complexity_to_file(file_path):
    """
    From i = 1 to 30 inclusive, write
    i  i*i  i**3  math.pow(2, i)  math.log(i)  math.log(i)*i

    to file using delimiter of your choice

    :param file_path : the file name with relative path information
    :return True if successful, False otherwise
    """
   #return False  # @todo - you fix this

    data = []
    for i in range(1, 31):
        data.append((i, i*i, i**3, math.pow(2,i), math.log(i), math.log(i)*i))

    with open(file_path, "wt", newline='') as fout:
        writer = csv.writer(fout, delimiter="\t")
        writer.writerows(data)
    return True


def read_complexity_data_from_file(file_path):
    """

    :param file_path : the file name with relative path information
    :return tuple of complexity data lists
    """
    #pass  # @todo - you fix this
    with open(file_path, 'rt') as fin:
        reader = csv.reader(fin, delimiter='\t')

        linear = []
        quadratic = []
        cubic = []
        exp = []
        log = []
        nlogn=[]
        for data in reader:
            linear.append(int(data[0]))
            quadratic.append(int(data[1]))
            cubic.append(int(data[2]))
            exp.append(float(data[3]))
            log.append(float(data[4]))
            nlogn.append(float(data[5]))

        return linear, quadratic, cubic, exp, log, nlogn



if __name__ == '__main__':
    # Phase 1 - Write data to a file
    FILE_PATH = os.path.join("data", "complexity.csv")

    if not write_complexity_to_file(FILE_PATH):
        print("Failed to write complexity data!")
        sys.exit(-1)  # This terminates the script
    else:
        print("successfully wrote data")

    # Initially treat as a tuple with data that you choose
    complexity_data = read_complexity_data_from_file(FILE_PATH)
    if complexity_data is None or len(complexity_data) == 0:
        print("Failed to read complexity data!")
        sys.exit(-1)  # This terminates the script


    # Split the tuple
    linear, quadratic, cubic, exp, log, nlogn = complexity_data

    # Now, plot the complexity data as shown on lecture slides
    # Need at least 5 different plots to submit to Scholar
    #
    # Plots must be labeled correctly with title and legend

    # Use distinct markers with dash lines between markers

    #@todo - you plot data
    fig = plt.figure()
    plt.xkcd()  # Fun style after PCSE's favorite cartoonist (Alumni Randall Monroe)
    plt.grid(True, lw=0.75) # By default, xkcd has lw=0.0

    plt.plot(linear, linear, label='linear')
    plt.plot(linear, log, label='log(n)')
    plt.plot(linear, nlogn, label='n log(n)')
    plt.xlabel("n", fontsize=18)
    plt.ylabel("value", fontsize=18)
    plt.title("My Complexity Plot (first.last.year)")
    plt.tight_layout() # Needed to avoid x/y label cutoff with xkcd style
    plt.legend()
    fig.savefig(os.path.join("data", "complexity3.png"))


    plt.plot(linear, quadratic, label='quadratic')
    plt.tight_layout() # Needed to avoid x/y label cutoff with xkcd style
    plt.legend()
    fig.savefig(os.path.join("data", "complexity4.png"))


    plt.plot(linear, cubic, label='cubic')
    plt.tight_layout() # Needed to avoid x/y label cutoff with xkcd style
    plt.legend()
    fig.savefig(os.path.join("data", "complexity5.png"))

    # Can only show part of exponential curve
    plt.plot(linear[:15], exp[:15], label='exp')
    plt.tight_layout() # Needed to avoid x/y label cutoff with xkcd style
    plt.legend()
    fig.savefig(os.path.join("data", "complexity6_small.png"))

    fig = plt.figure()
    plt.xkcd()  # Fun style after PCSE's favorite cartoonist (Alumni Randall Monroe)
    plt.grid(True, lw=0.75) # By default, xkcd has lw=0.0
    plt.plot(linear, linear, label='linear')
    plt.plot(linear, log, label='log(n)')
    plt.plot(linear, nlogn, label='n log(n)')
    plt.plot(linear, quadratic, label='quadratic')
    plt.plot(linear, cubic, label='cubic')
    plt.plot(linear, exp, label='exp')
    plt.xlabel("n", fontsize=18)
    plt.ylabel("value", fontsize=18)
    plt.title("My Complexity Plot (first.last.year)")
    plt.tight_layout() # Needed to avoid x/y label cutoff with xkcd style
    plt.legend()
    fig.savefig(os.path.join("data", "complexity6_big.png"))
