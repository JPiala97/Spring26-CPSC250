"""Code Design:

class MyClass:
    __init__(A, a, b)
    self.a = a
    .....

def plot_curve():
    pass

def set_parameters():
    pass

if __name__ == '__main__':
    set_parameters()
    plt.figure()
    plt.show()
    etc...
    #Set plotting information to display figure of a graph
"""

import numpy as np
import matplotlib.pyplot as plt



class Lissajous:
    def __init__(self, x_amp=1, y_amp=1, x_freq=3, y_freq=2, phase_shift=0, color='blue'):
        self.x_amp = x_amp
        self.y_amp = y_amp
        self.x_freq = x_freq
        self.y_freq = y_freq
        self.phase_shift = phase_shift
        self.color = color


    def set_parameters(self, x_amp, y_amp, x_freq, y_freq, phase_shift, color):
        self.x_amp = x_amp
        self.y_amp = y_amp
        self.x_freq = x_freq
        self.y_freq = y_freq
        self.phase_shift = phase_shift
        self.color = color

    def plot_curve(self):
        #Independent variable (Theta) for Lissajous
        theta = np.linspace(0, 2 *np.pi, 1000)
        x_pos = self.x_amp * np.sin(self.x_freq * theta + self.phase_shift)
        y_pos = self.y_amp * np.sin(self.y_freq * theta)

        # Plots for Lissajous using matplotlib
        plt.plot(x_pos,
                  y_pos,
                  color=self.color,
                  label=f"x_amp = {self.x_amp}, y_amp{self.y_amp}, x_freq = {self.x_freq}, y_freq = {self.y_freq}, phase={self.phase_shift:.2f}"
                  )

class Limacon:
    def __init__(self, a=1, b=1, color='green'):
        self.a = a
        self.b = b
        self.color = color

    def set_parameters(self, a=1, b=1, color='green'):
        self.a = a
        self.b = b
        self.color = color

    def plot_curve(self):
        theta = np.linspace(0, 2 * np.pi, 1000)

        r = self.a + self.b * np.cos(theta)
        x = r * np.cos(theta)
        y = r * np.sin(theta)

        plt.plot(x, y, color=self.color, label=f"a = {self.a}, b = {self.b}")







if __name__ == '__main__':

    # ----- Lissajous Class Plot --------

    curve1 = Lissajous()
    #print(curve1.x_amp, curve1.x_freq)
    plt.figure()
    curve1.plot_curve()
    plt.title('Lissajous Curve (jasper.piala.24)')
    plt.legend()
    plt.show()

    # ---------------------------------

    # ----------- Limacon Class Plot -----------
    curve2 = Limacon()
    plt.figure()
    curve2.plot_curve()
    plt.legend()
    plt.title("Limacon Curve (jasper.piala.24)")
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()

    # ---------------------------------




