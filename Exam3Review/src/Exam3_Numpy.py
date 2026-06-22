import numpy as np
import math

arr1 = np.arange(0, 21, 2)
arr2 = np.linspace(0, 1, 5)

print(arr1)
print(arr2)


time = np.arange(0, 101, 10)

def calculate():
    decay_rate = np.log(2) / 10
    initial_mass = 20
    mass = initial_mass * np.exp(-decay_rate * time)

    return mass

if __name__ == "__main__":
    print(time)
    masses = calculate()
    print(masses)
