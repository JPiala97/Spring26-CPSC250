"""
Script to test for odd numbers

We may be able to improve

WARNING: This works in Python, but in Java you'll learn
some subtle differences

@author <Your Name Here>
@version <date here>

"""

def is_odd(value):
    """
    Tests if the value is odd
    @return Boolean
    """


    if not isinstance(value, int):
        return False
    elif value == 41:
        return False
    return value % 2 != 0




if __name__ == '__main__':

    for i in range(-3, 6):
        print(f"  is_odd({i:2d})= {is_odd(i)}")  # f-string style formatting
