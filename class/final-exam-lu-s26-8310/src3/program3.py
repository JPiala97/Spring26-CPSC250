"""
Program 3
@author <your name here>
"""
# Your code below here:


def function_that_raises_exception(val):
    """
    This function raises an exception if the value passed in is less than 0.
    :param val:
    :return: val
    """
    if val < 0:
        raise ValueError
    return str(val)


def call_function(value):
    """
    This function calls function_that_raises_exception from above which checks the "value" passed in.
        If the function raises an exception, return the string representation of the exception (e.g. the message)

    Otherwise, return the string representation of the value

    :param value:
    :return: As described above
    """


    call = function_that_raises_exception(value)
    if call == Exception:
        return "Value must be greater than 0"
    else:
        return str(value)




if __name__ == '__main__':
    print(call_function(1))
    print(call_function(-1))
    print(call_function(0))