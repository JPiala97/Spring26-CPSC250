"""
Practice File input and plotting using Matplot lib
@author <your name here>
"""

import angles_module
import math
import matplotlib.pyplot as plt
import numpy as np
import os

# Read the file
relative_file_path = os.path.join("data", "angles_module.txt")
print(" File:", relative_file_path)
degs, rads = angles_module.read_angles(relative_file_path)
print("rads=", rads)

sin = np.sin(rads)

fig = plt.figure
plt.xkcd()
plt.plot(degs, sin, 'b-', label= 'sine')
plt.xlabel('degrees')
plt.ylabel('value')
plt.title("sine Function (jasper.piala.2024)")
plt.tight_layout()
plt.grid(True, lw=1.0)
plt.show()
plt.savefig(os.path.join('data', 'sine_angles_module.png'))

