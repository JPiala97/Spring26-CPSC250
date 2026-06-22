


import numpy as np
import matplotlib.pyplot as plt
import math

# Create x values from 1 to 5 (inclusive)
x = np.linspace(1, 12, 40)         # [1, 2, 3, 4, 5]

# Create y values using a mathematical relationship
y = x ** 2                    # Squares each value → [1, 4, 9, 16, 25]

# Plot the data as a line graph
plt.plot(x, y)              # x values on horizontal axis, y values on vertical axis

# Label the x-axis
plt.xlabel("X values")   # Text shown below the x-axis

# Label the y-axis
plt.ylabel("Y values")  # Text shown beside the y-axis

# Add a title to the graph
plt.title("y = x^2")   # Title displayed at the top

# Display the graph
plt.show()            # Renders and shows the plot window


#plt.figure()   # Creates a new blank figure (canvas) to draw plot
#plt.plot()   #Draws on that blank canvas Ex: plt.plot(x1, y2)


