# Exam3_Review.py
# Review exercises for Inheritance, Exceptions, Numpy, Matplotlib, CSV

import numpy as np
import matplotlib.pyplot as plt
import math
import csv
import os

# -----------------------------
# EXERCISE 1: Inheritance
# -----------------------------
class Character:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"The character's name is {self.name}"

    def __lt__(self, other):
        order = {"Hero": 0, "Villain": 1}
        return order[type(self).__name__] < order[type(other).__name__]

class Hero(Character):
    def __str__(self):
        return f"The hero's name is {self.name}"

class Villain(Character):
    def __str__(self):
        return f"The villain's name is {self.name}"


# -----------------------------
# EXERCISE 2: Exceptions
# -----------------------------
class NegativeNumberException(Exception):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return f"Negative value: {self.value}"

def safe_sqrt(x):
    if x < 0:
        raise NegativeNumberException(x)
    return math.sqrt(x)

def safe_divide(a, b):
    try:
        a = float(a)
        b = float(b)
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except ValueError:
        return "Invalid input, please enter a number"


# -----------------------------
# EXERCISE 3: Numpy & Matplotlib
# -----------------------------
def make_arrays():
    x = np.linspace(-7, 7, 499)
    x_squared = x ** 2
    x_sin = np.sin(x)
    x_sin_product = x_squared * x_sin
    return x, x_squared, x_sin, x_sin_product

def plot_arrays():
    x, x_squared, x_sin, x_sin_product = make_arrays()
    plt.plot(x, x_squared, label="x^2", color='saddlebrown')
    plt.plot(x, x_sin, label="sin(x)", color='green')
    plt.plot(x, x_sin_product, label="x^2 * sin(x)", color='blue')
    plt.title("CPSC 250 Exam Review Graph")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.legend()
    plt.show()


# -----------------------------
# EXERCISE 4: Radioactive Decay using Numpy
# -----------------------------
def radioactive_decay():
    time = np.arange(0, 101, 10)
    decay_rate = np.log(2) / 10
    initial_mass = 20
    mass = initial_mass * np.exp(-decay_rate * time)
    return time, mass


# -----------------------------
# EXERCISE 5: CSV Reading & Sorting
# -----------------------------
def read_characters(file_path):
    string_to_class = {
        "Hero": Hero,
        "Villain": Villain
    }
    characters = []

    with open(file_path, newline='') as csvfile:
        reader = csv.reader(csvfile)
        header_skipped = False
        for row in reader:
            if not header_skipped:
                header_skipped = True
                if row[0].lower() == "name":
                    continue
            if len(row) < 2:
                continue
            name, type_str = row[0].strip(), row[1].strip()
            try:
                cls = string_to_class[type_str]
                characters.append(cls(name))
            except KeyError:
                print(f"Warning: Invalid type '{type_str}' for '{name}', skipping")
    characters.sort()
    return characters


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    # Inheritance demo
    heroes = [Hero("Ironman"), Hero("Thor")]
    villains = [Villain("Thanos")]

    print("\nHeroes:")
    for h in heroes:
        print(h, type(h))

    print("\nVillains:")
    for v in villains:
        print(v, type(v))

    # Exceptions demo
    print("\nSquare roots:")
    for val in [4, 16, -9]:
        try:
            print(safe_sqrt(val))
        except NegativeNumberException as e:
            print(e)

    print("\nDivision:")
    print(safe_divide(10, 2))
    print(safe_divide(5, 0))
    print(safe_divide("abc", 2))

    # Numpy & Matplotlib demo
    print("\nPlotting arrays...")
    plot_arrays()

    # Radioactive decay demo
    print("\nRadioactive decay:")
    t, masses = radioactive_decay()
    print("Time:", t)
    print("Masses:", masses)

    # CSV demo (replace with your path!)
    print("\nReading characters from CSV...")
    DATA_FILE = os.path.join("data", "big_list.csv")  # adjust path if needed
    characters = read_characters(DATA_FILE)
    print("\nSorted Characters:")
    for c in characters:
        print(c, type(c))