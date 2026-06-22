"""
We will practice with a few string methods
(yes, several of these should look familiar)

Many of these only require one line of code for base case,
plus protection from None references.

Make sure the string is valid before attempting.

Just return None if invalid input.

There are a few style/naming issues to fix along the way.

E.g. I called the parameter 'input', which "shadows" a Python function.
Change that name!

Fix these style/formatting issues first!
The tests assume the names are correct!

@author <Your Name Here>
@version <Date Here>

"""

def lower(word):
    """
    @param input either a valid string or None reference
    @return String with all lower case string or None
    """
    if word is str(word):
        return word.lower()
    else:
        return None



def upper(word):
    """
    @param input either a valid string or None reference
    @return String with all upper case string or None
    """
    if word is str(word):
        return word.upper()
    else:
        return None

def first_three(word):
    """
    Get the first three characters of a string
    @param input either a valid string of at least 3 characters or None reference
    @return String of three letters or None
    """
    if word is str(word):
        return word[:3]
    else:
        return None


def last_four(word):
    """
    Get the last for characters of a string
    @param input either a valid string of at least 4 characters or None reference
    @return String of four letters or None
    """
    if word is str(word):
        return word[-4:]
    else:
        return None

def every_other(word):
    """
    @param input either a valid string of at least 3 characters or None reference
    @return String containing every other letter of input or None
    """
    if word is str(word):
        return word[::2]
    else:
        return None


def format_price(price):
    """
    Formatted price with up to 3 whole digits.  For example,
    given 3.141  formatted string is "$  3.14"

    Hint:  Review your string formatting as discussed in CPSC 150/250 lecture
           and ZyBooks

    @param price - a valid number (float or int)
    @return String formatted with $ and .
    """
    if price is float(price) or int(price):
        return f'${price:>6.2f}'
    else:
        return None


if __name__ == '__main__':
    # Nothing to change in main method
    # Just given for you to test

    import math
    print("lower('United States of America') = ", lower('United States of America'))
    print("upper('United States of America') = ", upper('United States of America'))  # This is correct function name
    print("first three of `cat in the hat` is :", first_three("cat in the hat"))  # This is correct function name
    print("last four of `CNU Captains` is :", last_four("CNU Captains"))
    print("every other letter of `CNU Captains` is :", every_other("CNU Captains"))
    print("  Two decimal with $ sign : ", format_price(math.pi))
