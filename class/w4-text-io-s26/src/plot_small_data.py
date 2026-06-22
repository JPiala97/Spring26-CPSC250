"""
Read in small data from file,and plot the output

Demo in class

"""
import os
from src import small_data
import matplotlib.pyplot as plt

file_path = os.path.join('data','small_data')
linear, quadratic, cubic = small_data.read_data(file_path)

fig = plt.figure()
plt.plot(linear, linear, 'rx', label = 'linear')
plt.plot(quadratic,quadratic, 'go', label = 'quadratic')
plt.plot(cubic,cubic, 'bs', label = 'cubic')
plt.xlabel('number', fontsize = 24)
plt.ylabel('value', fontsize = 24)
plt.title('my small data plot(first.last.year)')
plt.legend()
fig.savefig(os.path.join('data', 'small_data.png'))
plt.show()
