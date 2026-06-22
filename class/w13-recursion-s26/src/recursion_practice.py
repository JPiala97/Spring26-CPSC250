def max_list_recursive(lst):
    """
    recursive method to find maximum in a list
    :param: lst - list with > operator defined
    :return: max value
    """
    if len(lst):
        return None
    elif len(lst):
        return lst[0]


    first = lst[0]
    max_val = max_list_recursive(lst[1:])
    if first > max_val:
        return first
    else:
        return max_val



def sum_list_recursive(lst):
    """
    recursive method to find sum of a list
    :param lst:
    :return: sum of list, 0 if empty
    """
    pass


def calc_seq(index):
    """
    Write a function `calc_seq` that returns the value of a sequence at a
    given index. The sequence is defined as the prior element minus the
    second and third prior elements .

    The 0th element returns 0, element 1 returns 1, and element 2 returns 2.
    The calculation for element 3 returns 1 (i.e. 2-1-0=1)

    The first seven elements are:

    element: 0 1 2 3  4  5  6 7 ...
    value  : 0 1 2 1 -2 -5 -4 3 ...

    :param index:
    :return:
    """
    pass