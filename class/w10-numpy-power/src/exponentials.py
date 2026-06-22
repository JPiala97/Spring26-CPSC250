import numpy as np
import os
import scipy.special  # Special scientific calculations
import sys
import matplotlib.pyplot as plt


x_lin = np.linspace(0, 32, 50)
ex_lin = np.exp(x_lin)

fig = plt.figure()
plt.plot(x_lin, ex_lin, 'r*:')
plt.xlabel("x")
plt.ylabel("exp(x)")
plt.title("Exponential - Linear Scale! (first.last.yy)")
fig.savefig(os.path.join("data", "exponential_linear.png"))

fig = plt.figure()
plt.plot(x_lin, ex_lin, 'r*:')
plt.xlabel("x")
plt.ylabel("exp(x)")
plt.yscale('log')
plt.title("Exponential - Log Scale! (first.last.yy)")
fig.savefig(os.path.join("data", "exponential_logscale.png"))

plt.show()
#study for numpy / np.linspace / isinstance / try / exceptions /