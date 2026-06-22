"""Numpy: A faster way to store and manipulate a list of numbers (arrays)

np.array -> make a list into an array
np.array([1, 2, 3])  -> Actual Data
"Here are my actual values"

np.arange -> like range but with decimals allowed, generated nums w/ step size
"Give me every step size of X"
np.arange(0, 10, 2)   | start, stop, step |  -> step size
output: [0, 2, 4, 6, 8]



np.linspace -> even spacing by count, divides a range into a fixed number of points
"From X, Give me N evenly spaced points all the way to Y"
np.linspace(0, 10, 5)     -> num of points
output: [0, 2.5, 5, 7.5, 10]
"""
import numpy as np


#Array shapes + Dimensions
a = np.array([1, 2, 3])       #1D Array
b = np.array([[1,2], [3,4]])    #2D Array

print(a.shape) #Output: (3,) 1D w/ 3 elements
print(b.shape) #Output: (2, 2) 2 rows, 2 cols

#Shapes
b1 = np.array([[1,2,3], [4, 5, 6]])
print(b1.shape) #Output: (2 3)  '2 rows 3 columns'


#Indexing
print(a[0]) #Output: 1
print(a[1]) #Output: 2
print(b[0]) #Output: [1 2]
print(b[1]) #Output: [3 4]
print(b[0, 1])

#Slicing
a = np.array([1, 2, 3])
b = np.array([[1,2], [3,4]])
    #2D Slicing
print(b[:, 1])  #Output: [2 4] The sub-index b[1][1] of b[1] b.array
print(b[1:,])   #Output: [3 4] The index[1] or b[1]

#Basic Operations:
print(a + 10)  #Output: [11, 12, 13]
print(a * 2)   #Output: [2, 4, 6]
print(b + 10)  #Output: [[11 12] [13 14]]

#Boolean filtering
a1 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(a1[a1 > 5])  #Output: [6 7 8 9 10]


#Common Functions
print(np.sum(a))  #Output: 6  -> sum of all num in array
print(np.mean(a)) #Output: 2.0 -> Mean of all num in array
print(np.max(a))  #Output: 3 -> Max num in array
print(np.min(a))  #Output: 1 -> Smallest num in array

print(np.sum(b)) #Output: Same as a, sum of all nums in array

"""
#Why NUMPY exists: 
 for i in list: 
     print(i)  
     
 array + 10 
"""
list = [1, 2, 3]
for i in list:
    print(i)

#Versus
a + 10





