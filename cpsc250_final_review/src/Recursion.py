"""RECURSION:
Recursion(n):
    base case
    ....
return 2 * Recursion(n - 1)    #recursive case
"""

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
#How it works:
# 3 * factorial(2)
# 3 * factorial(1)
# 3 * 2 * 1
# = 6

def sum_n(n):
    if n == 0:
        return 0
    return n * sum_n(n-1)

#sum_n(3)
#= 3 + 2 + 1 + 0
#= 6


def countdown(n):
    if n == 0:
        print("Done")
        return
    print(n)
    countdown(n-1)

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)   #infinite recursion

def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
#fib(4)
#= fib(3) + fib(2)

#fib(3)
#= fib(2) + fib(1)

#fib(2)
#= fib(1) + fib(0)
# Now substitute base cases
#fib(1)=1
#fib(0)=0
#So fib(4) = 3




"""
Common Mistakes:

def f(n):
    return n * f(n-1)            #Infinite Recursion 
    
if n ==1: 
    return 0                    # Wrong logic 
    
return f(n)                     # infinite loop 

"""