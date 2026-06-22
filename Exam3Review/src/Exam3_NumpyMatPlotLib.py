import numpy as np
import matplotlib.pyplot as plt
import os



def make_tuple():
    x = np.linspace(-7, 7, 499)


    x_squared = x ** 2
    x_sin = np.sin(x)
    e_by_e = x_squared * x_sin

    return x, x_squared, x_sin, e_by_e


if __name__ == "__main__":

    x, x_squared, x_sin, e_by_e = make_tuple()
    plt.plot(x, x_squared,label="x^2", color='saddlebrown')
    plt.plot(x, x_sin, label="sin(x)", color='green')
    plt.plot(x, e_by_e, label="x^2 * sin(x)", color='blue')
    plt.title("I love CPSC250 Graphs")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()    #shows labels from "label="
    plt.grid()      #shows background grid


    #plt.savefig(os.path.join("data", "plot.png"))  #saves image instead of displaying it, always savefig first before show if using both

    plt.show()


