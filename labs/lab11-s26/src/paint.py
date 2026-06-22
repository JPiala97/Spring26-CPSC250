"""Code Design:________________________________

imports .....

class Paint:
    init(self):

    print("Welcome to Paint")
    self.root = Tk()
    ......
    self.cmd_label = (Configure events/commands/effects)
    canvas = (canvas sizes in rows, columns, columnspan)
    ......
    self.color_btn = Button(Assign buttons to commands/events/triggers)
    ......
    self.size_btn = Button(different sizes of the buttons from small - large)
    .....
    self.clear_button = Button(one button to erase all drawings and resets to original canvas)
    .....
    self.quit_button = Button(Button to close out the program)

def set_color():
    initializes the colors to be set

def brush_sizes():
    initializes the sizes to be set


def brush(self, params):
    Creates the brush styles.

if __name__ == "__main__":
    paint = Paint()
    paint.root.mainloop()
    root.configurations()
"""
import tkinter as tk

"""vvvvvvvvvvvvvvv Copy and pasted code paint_example.py to run and see command effects vvvvvvvvvv
class Paint:
    def __init__(self, root):
        self.root = root
        self.root.title("Paint")
        self.root.geometry("800x600")

        self.canvas = tk.Canvas(self.root, bg="white")
        self.canvas.grid(row=1, column=0, columnspan=5, sticky="nsew")

        self.pen_color = "black"
        self.pen_size = 5

        self.canvas.bind("<B1-Motion>", self.paint)

    def brush(self, event):
        x1, y1 = event.x - self.pen_size, event.y - self.pen_size
        x2, y2 = event.x + self.pen_size, event.y + self.pen_size
        self.canvas.create_oval(x1, y1, x2, y2, fill=self.pen_color, outline=self.pen_color)

if __name__ == "__main__":
    root = tk.Tk()
    root.rowconfigure(1, weight=1)
    root.columnconfigure(0, weight=1)
    app = Paint(root)
    root.mainloop()
^^^^^^^^^^^^ Copy and pasted code paint_example.py to run and see command effects ^^^^^^^^^^^^^^^^^^"""


class MyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("GooeySplatter GUI")
        self.root.geometry("1000x750")

        self.canvas = tk.Canvas(self.root, bg="light sky blue")
        self.canvas.grid(row=1, column=0, columnspan=9, sticky="nsew")

        self.pen_color = "azure2"
        self.pen_size = 5

        self.clr1_btn = tk.Button(self.root, text="Original Color", command=lambda: self.set_color("azure2"))
        self.clr1_btn.grid(row=0, column=4, padx=5)

        self.clr2_btn = tk.Button(self.root, text="Yellow", command=lambda: self.set_color("yellow"))
        self.clr2_btn.grid(row=0, column=5, padx=5)

        self.clr3_btn = tk.Button(self.root, text="Pink", command=lambda: self.set_color("pink"))
        self.clr3_btn.grid(row=0, column=6, padx=5)

        self.clr4_btn = tk.Button(self.root, text="Green", command=lambda: self.set_color("green"))
        self.clr4_btn.grid(row=0, column=7, padx=5)

        self.clr5_btn = tk.Button(self.root, text="Blue", command=lambda: self.set_color("DeepSkyBlue3"))
        self.clr5_btn.grid(row=0, column=8, padx=5)

        self.sml_btn = tk.Button(self.root, text="Small", command=lambda: self.brush_size(5))
        self.sml_btn.grid(row=0, column=1, pady=5)

        self.medium_btn = tk.Button(self.root, text="Medium", command=lambda: self.brush_size(10))
        self.medium_btn.grid(row=0, column=2, pady=5)

        self.large_btn = tk.Button(self.root, text="Large", command=lambda: self.brush_size(20))
        self.large_btn.grid(row=0, column=3, pady=5)

        self.quit_btn = tk.Button(self.root, text="Quit", command=self.root.destroy)
        self.quit_btn.grid(row=0, column=9, padx=5)

        self.cmd_label = tk.Label(self.canvas, text="Welcome to GooeySplatter GUI")
        self.cmd_label.grid(row=2, column=1)

        self.clear_btn = tk.Button(self.root, text="Clear", command=self.clear_button)
        self.clear_btn.grid(row=0, column=0, padx=5, pady=10)

        self.canvas.bind("<B1-Motion>", self.brush)

    def set_color(self, color):
        self.pen_color = color


    def brush_size(self, size):
        self.pen_size = size


    def clear_button(self):
        self.canvas.delete("all")


    def brush(self, event):
        x1, y1 = event.x - self.pen_size, event.y - self.pen_size
        x2, y2 = event.x + self.pen_size, event.y + self.pen_size
        self.canvas.create_oval(x1, y1, x2, y2, fill=self.pen_color, outline=self.pen_color)

if __name__ == "__main__":
    root = tk.Tk()
    root.rowconfigure(1, weight=1)
    root.columnconfigure(0, weight=1)
    app = MyGUI(root)
    root.mainloop()





"""Sources: 

Youtube Video Tkinter Paint App: 
https://www.youtube.com/watch?v=8Iok0IxHjsg&t=55s

Tkinter Color Chart: 
https://cs111.wellesley.edu/archive/cs111_fall14/public_html/labs/lab12/tkintercolor.html

Tkinter Documentation:
https://docs.python.org/3/library/tk.html

Personal Gitlab Repo: 
https://student-gitlab.sec.cnu.edu

How to Position Widgets in a Canvas:
https://www.tutorialspoint.com/python/tk_grid.htm
"""
