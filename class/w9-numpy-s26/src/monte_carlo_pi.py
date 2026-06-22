"""
Practice File input and plotting using Matplot lib
@author <your name here>
"""

import matplotlib.pyplot as plt
import numpy as np
import os
import random

#https://docs.python.org/3/library/random.html
#random.seed(a=12, version=2) # Set seed to value to force same samples
                              # Normally use system clock as randomizer
x_rand = []
for i in range(10):
    x_rand.append(random.uniform(-1.0, 1.0))

print(x_rand)

#np.random.seed(12)
x_np = np.random.uniform(-1.0, 1.0, 25)
print(x_np)


def sample_xy(n=1e5):
    """
    Generate numpy array for x,y coordinates
    :param n: number of samples
    :return: x,y values
    """

    x = np.random.uniform(-1.0, 1.0, n)
    y = np.random.uniform(-1.0, 1.0, n)
    return x,y

def approx_pi(n):
    """
    Approximate pi with n random samples
    """
    x, y = sample_xy(n)
    r = np.sqrt(x*x + y*y)
    rc = r <= 1.0
    pi = np.arctan2(y, x)
    return pi, rc




if __name__ == '__main__':

    fig = plt.figure()
    plt.plot([-1, 1, 1, -1, -1], [1, 1, -1, -1, 1], 'k')

    # How do we plot a circle
    # plot a circle here


    plt.axis([-1, 1, -1, 1])
    plt.axis('equal')
    plt.grid(True)
    plt.xticks([-1., -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0])
    plt.yticks([-1., -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0])
    fig.savefig(os.path.join("data", "circle_in_square.png"))



    # Do pi approximation here
    
