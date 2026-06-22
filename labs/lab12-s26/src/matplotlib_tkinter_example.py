"""
In this file you will find an example of how to use the matplotlib library to graph a function in a tkinter window.
"""

import tkinter as tk
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class ExampleGrapher(tk.Frame):

    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self.create_widgets()

        # Initialize offset for moving the graphed values
        self.offset = 0

    def create_widgets(self):
        # Create a canvas widget to graph the function
        self.canvas = tk.Canvas(self, width=500, height=500)
        self.canvas.grid(row=1, column=0, columnspan=2, sticky="nsew")

        # Initialize the canvas widget with a blank graph
        self.fig = plt.figure()
        self.canvas_agg = FigureCanvasTkAgg(self.fig, master=self.canvas)
        self.canvas_agg.draw()
        self.canvas_agg.get_tk_widget().pack()

        # Create a button to graph the function
        self.button = tk.Button(self, text="Graph", command=self.graph)
        self.button.grid(row=2, column=0, columnspan=2, sticky="ew")

    def graph(self):
        # Create data to graph
        x = np.linspace(-10, 10, 100)
        # The offset is used to show the dataset is different for each press of the graph button
        y = np.sin(x+self.offset)

        # Clear the canvas widget
        # Plot the figure in the canvas widget
        self.fig.clear()
        plt.plot(x, y)
        self.canvas_agg.draw()

        # Increment the offset
        self.offset += 1



if __name__ == '__main__':
    grapher = tk.Tk()
    grapher.title("Example Grapher")
    app = ExampleGrapher(master=grapher)
    app.mainloop()