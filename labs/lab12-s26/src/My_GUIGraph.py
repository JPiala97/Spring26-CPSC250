"""Code Design:
imports.....

class MyGUI(tk.Frame):
    __init__():
        super().__init__(master)
        self.master = master
        self.pack()
        self.create_widgets()
        self.offset = 0

    def clear_btn(self):
        .......

    def create_widgets(self):
        ...... 
        
    def graph(self):
        ...... 

if __name__ == "__main__":

    graph = tk.Tk()
    graph.title("Goooeey GUI Graph")
    app = MyGUI(master=graph)
    app.mainloop()

End Code Design"""

import tkinter as tk
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MyGUI(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.grid(sticky="nsew")

        #Scale to fit matplotlib in window of GUI
        self.master.grid_rowconfigure(0, weight=1)
        self.master.grid_columnconfigure(0, weight=1)

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=1)
        self.columnconfigure(3, weight=1)

        self.rowconfigure(3, weight=1)
        self.offset = 0



        # Functions and Inputs
        tk.Label(self, text="Enter Function").grid(row=0, column=0)
        self.func_entry = tk.Entry(self)
        self.func_entry.grid(row=0, column=1)

        # x min label and entry
        tk.Label(self, text="X min").grid(row=1, column=0)
        self.xmin_entry = tk.Entry(self)
        self.xmin_entry.grid(row=1, column=1)

        # x max label and entry
        tk.Label(self, text="X max").grid(row=1, column=2)
        self.xmax_entry = tk.Entry(self)
        self.xmax_entry.grid(row=1, column=3)


        tk.Button(self, text="Graph", command= self.graph).grid(row=2, column=0)
        tk.Button(self, text="Clear", command= self.clear_btn).grid(row=2, column=1)

        # Embed MatplotLib to tkinter
        self.fig = plt.figure(figsize=(9, 6))
        self.canvas_agg = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas_agg.get_tk_widget().grid(row=3, column=0, columnspan=4, sticky="nsew")

    def graph(self):
        xmin = float(self.xmin_entry.get())
        xmax = float(self.xmax_entry.get())

        x = np.linspace(xmin, xmax, 100)
        y = np.sin(x + self.offset)

        self.fig.clear()

        plt.plot(x, y)

        self.canvas_agg.draw()
        self.canvas_agg.draw_idle()
        self.canvas_agg.flush_events()

        self.offset += 1

    def clear_btn(self):
        self.fig.clear()
        self.canvas_agg.draw()



if __name__ == "__main__":
    root = tk.Tk()
    root.title("Goooeey GUI Graph")
    root.geometry("1800x1400")
    app = MyGUI(master=root)
    app.mainloop()

    #GUI graphs whatever function you input in the function text box!!!

"""Sources: 

Youtube: 
https://www.youtube.com/watch?v=2MQEHYjfrf8

https://www.youtube.com/watch?v=Zw6M-BnAPP0

Tkinter Documentation:
https://docs.python.org/3/library/tk.html

Matplotlib Documentation:
https://matplotlib.org/stable/users/explain/quick_start.html

Personal Gitlab Repo: 
https://student-gitlab.sec.cnu.edu

How to Position Widgets in a Canvas:
https://www.tutorialspoint.com/python/tk_grid.htm
"""