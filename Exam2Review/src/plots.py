

import matplotlib.pyplot as plt
from program1 import read_plot_data
import os

time, x, y = read_plot_data(os.path.join("data", "math.txt"))

fig = plt.figure()
plt.plot(time, x, label="X")
plt.plot(time, y, label="Y")
plt.xlabel("Time")
plt.ylabel("Value")
plt.title("Time Data (first.last.yy)")
plt.legend()

plt.show()

