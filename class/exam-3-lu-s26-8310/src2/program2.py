"""
Program 2

Module defines the functions/methods as defined by docstrings below

@author <your name here>
"""
import numpy as np

def generate_x_data(min_val, max_val, step_size):
    """
    Return a Numpy array starting at min_val and going to max_val
    with a step size. The max_val is not included in the array.
    e.g given min_val = 0, max_val=6, and step_size = 1
    return numpy array or list with [0,1,2,3,4,5]

    :return: instance of numpy array
    """
    return np.arange(min_val, max_val+1, step_size)

def numpy_trig(x_data):
    """
    Return numpy array of values with sin and cos^2 of x_data.
    e.g given numpy array x_data = [0,1,2,3,4,5]
    for example:
        return numpy array of [sin(0), sin(1), sin(2), sin(3), sin(4), sin(5)]
        and [cos(0)^2, cos(1)^2, cos(2)^2, cos(3)^2, cos(4)^2, cos(5)^2]

        Note: ^2 is the square. for example:
            cos(1)^2 = cos(1) * cos(1)

    :return: two numpy arrays, one for sin and one for cos^2 of x_data as a tuple in that order
    """
    x_squared = x_data ** 2
    sin = np.sin(x_data)
    cos = np.cos(x_squared)

    return sin, cos

def fourier_series(t, a0, a1, b1, a2, b2):
    """
    In this problem, you will be asked to evaluate a 4-term Fourier series using numpy.
    You will be given a numpy array t and five parameters that you will use to evaluate the Fourier series.

    Given a numpy array t and coefficients a0, a1, b1, a2, and b2, the Fourier series will follow this pattern:
        f(t) = a0 + a1*cos(2*pi*t) + b1*sin(2*pi*t) + a2*cos(4*pi*t) + b2*sin(4*pi*t)

    You should return one numpy array of equal length to the input array t: f(t)

    :param t: Numpy array of time values
    :param a0: the constant term of the Fourier series
    :param a1: the coefficient of the first cosine term
    :param b1: the coefficient of the first sine term
    :param a2: the coefficient of the second cosine term
    :param b2: the coefficient of the second sine term
    :return: a numpy array
    """
    calc = a0 + a1*np.cos(2*np.pi*t) + b1*np.sin(2*np.pi*t)

    return np.arange(0, calc+1)
    


if __name__ == '__main__':
    # Write your own test code here or use what I have provided:

    print("Get the x-data:")
    x = generate_x_data(0.0, 6.0, 1)
    print("    x data  =", x)

    # x = np.array([0, 1, 2, 3, 4, 5])  # In case first function does not work
    # print("Get the fourier series of x-data:")
    # fourier_data = numpy_trig(x, 1, 2, 3, 4, 5)
    # print("    data   =", fourier_data)