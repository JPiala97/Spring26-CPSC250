"""
Tasks
Part 1 — Read the file
Skip the header row
Store:
days (first column)
temps (second column)
Convert both to integers

Part 2 — Convert to NumPy
Convert both lists into NumPy arrays

Part 3 — Plot
Plot Day vs Temperature
Add:
x label = "Day"
y label = "Temperature"
title = "Daily Temperatures"
"""

import os
import csv
import numpy as np
import matplotlib.pyplot as plt

def read_file(file_path):
    Temps_D= []
    Temps_T= []
    with open(file_path) as csv_file:
        csv_reader = csv.reader(csv_file)

        for row in csv_reader:
            if not row:
                continue
            if len(row) < 2:
                continue
            if row[0].strip().startswith('#'):
                continue

            if row[0].isdigit():
                days = int(row[0])
            else:
                continue
            if row[1].isdigit():
                temp = int(row[1])
            else:
                continue

            Temps_D.append(days)
            Temps_T.append(temp)

        return Temps_D, Temps_T

if __name__ == "__main__":
    element_file_path = os.path.join('data','temps.csv')
    new_temps = read_file(element_file_path)

    #Convert it into np.array not just x = new_temps[0] etc.
    x = np.array(new_temps[0])
    y = np.array(new_temps[1])

    plt.xlabel("Days")
    plt.ylabel("Temperature")
    plt.title("Daily Temperatures")

    plt.plot(x, y)
    plt.show()




