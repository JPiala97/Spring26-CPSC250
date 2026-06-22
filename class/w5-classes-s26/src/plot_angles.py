"""
Introduce the MatPlotLib module and plot our
sine and cosine data vs. degrees

1) Read from existing data file (created by angles.py)
2) Plot sine and cosine data vs. degrees (on x-axis)
3) Label, legend, and title


"""
import matplotlib.pyplot as plt
import os
from angles import read_angle_data

angle_data = read_angle_data(os.path.join("data", "angle_data.csv"))


# Need lists for each argument of plot, so separate data

deg = []
rad = []
sin = []
cos = []
for data in angle_data:
    deg.append(data[0])
    rad.append(data[1])
    sin.append(data[2])
    cos.append(data[3])



fig = plt.figure()  # New figure
plt.xkcd()  # show with and without xkcd style
plt.plot(deg, sin, 'rx:', label='sine')
plt.plot(deg, cos, 'bo:', label='cosine')
plt.xlabel("Angle (degrees)", fontsize=24)
plt.ylabel("Value", fontsize=24)
plt.title("My Trig plot (first.last.year)")
plt.legend()
plt.grid(True, lw=0.75) # By default, xkcd has lw=0.0
plt.tight_layout() # Needed to avoid x/y label cutoff
fig.savefig(os.path.join("data", "angles.png"))
plt.show()









