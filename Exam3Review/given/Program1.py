"""

Numpy and MatPlotLib


Define a function that

first generates a numpy array variable to serve as your x axis values.

In my description, I'll call it x, but pylint wants a longer name.
Your choice.

Let x range from a minimum of -7 to a maxmium of 7
with between 199 and 499 points equally spaced points.
You choose number of points.


Given, x calculate
1) x squared (e.g. x times x)
2) sine of x
3) element-by-element product of x squared times sine of x

return a tuple of four numpy arrays with x and the 3 calculations above

Then plot the values as directed below.

You must define a function, call the function, and plot the data
for full credit.

"""

import numpy as np
import os
import matplotlib.pyplot as plt


def make_tuple():
    x = np.linspace(-7, 7, 499)
    x_squared = x ** 2 # x * x
    x_sin = np.sin(x)
    e_by_e = x_squared * x_sin

    return x, x_squared, x_sin, e_by_e




if __name__ == '__main__':

    # @todo - call your function and get the values
    x, x_squared, x_sin, e_by_e = make_tuple()

    # @todo - plot the last three values vs. the first array
    # e.g. plot x squared vs. x, with x on the x-axis
    # Your plot should have 3 curves on the same MatPlotLib plot
    fig = plt.figure()
    plt.plot(x, x_squared, label="x^2", color='saddlebrown')
    plt.plot(x, x_sin, label="sin(x)")
    plt.plot(x, e_by_e, label="x^2 * sin(x)")
    plt.title("I love CPSC 250 so much!!!")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.legend()
    # plt.show()

    plt.savefig(os.path.join("data", "plot.png"))