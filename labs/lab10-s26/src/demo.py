# Let's do a simple example where we plot the sine curving using numpy in matplotlib!

# step 1: make sure we are importing numpy and matplotlib!
import numpy as np
import matplotlib.pyplot as plt


# step 2: create a value of samples for the x-axis!
x = np.arange(0, 5*np.pi, 0.1)  # this is in the format (start, stop, step)
print("x axis values: ", x)

# make the y-axis values by simply taking the sin(x)
y_sin = np.sin(x)
print("y axis values: ", y_sin)


# step 3: now lets plot cosine!
# we already have a perf set of x-axis values so lets just reuse them
y_cos = np.cos(x)


# step 4: set up a matplotlib figure!
fig, axs = plt.subplots(3,1, num="sample plot by Liz")

# add the sine graph
axs[0].plot(x, y_sin, color='blue', label="sin")  # the label will be the value in the legend
axs[0].set_title("sin(x)")

# add the cosine graph
axs[1].plot(x, y_cos, color='red', label="cos")  # the label will be the value in the legend
axs[1].set_title("cos(x)")

# make a weird third plot!
axs[2].plot(x, y_sin/y_cos, color='green', label="sin/cos")  # the label will be the value in the legend
axs[2].set_title("sin(x)/cos(x)")

fig.legend()  # initialize the figure legend
fig.tight_layout()  # just improves the spacing between the plots


# step 5: save the figure!
plt.savefig("Liz_sample_plot.png")


# step 6: display the plot
plt.show()
