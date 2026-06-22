import tkinter as tk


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

    def paint(self, event):
        x1, y1 = event.x - self.pen_size, event.y - self.pen_size
        x2, y2 = event.x + self.pen_size, event.y + self.pen_size
        self.canvas.create_oval(x1, y1, x2, y2, fill=self.pen_color, outline=self.pen_color)


if __name__ == "__main__":
    root = tk.Tk()
    root.rowconfigure(1, weight=1)
    root.columnconfigure(0, weight=1)
    app = Paint(root)
    root.mainloop()
