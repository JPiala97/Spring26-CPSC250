import matplotlib.pyplot as plt
import struct
import os


def plot_star_data(filepath):
    """
    Given a valid filepath, you will read a binary file that consists of two "columns" of double precision floating point numbers.
    The format is little endian. Once you have read the data plot the first column vs the second column (x axis is the first column).

    You should always properly label your plot!
        - In this case since there are no units you can title the x and y axes "x" and "y".
        - The title should be "Star Plot - (first.last.yy)"
        - Turn in this figure to scholar

    Hint: You will know that you are plotting the data correctly if the name of this function makes sense.

    :param filepath:
    :return:
    """
    pass


if __name__ == "__main__":
    file = os.path.join("data", "star.dat")
    plot_star_data(file)
