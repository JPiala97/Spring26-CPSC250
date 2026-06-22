"""
Program 2

This program is based on Characters in the Marvel Cinematic Universe.


  * I have some data that has four types of characters.
    * Asgardian, Avenger, Guardian, and Wakanda
    * each of these types "is-a" Character with a name (from given folder)
    * See the given data files for examples
  * Define a new class for each type (2 points each)
    * You may do so in `program2`, or separate file(s). Your choice.
  * Use the classes you wrote as directed in `program2.py` main (10 points)
     * Create list of instances as described (5 points)
     * Use list and print as described in main (5 points)
@author Andrew Farney
 vvvvvvvvvvv you code below here vvvvvvvvvvvvvv
"""
# pylint: disable=C0103

# I'll give you these imports
from given.character import Character


class Asgardian(Character):
    def __init__(self, name):
        super().__init__(name)

class Avenger(Character):
    def __init__(self, name):
        super().__init__(name)

class Guardian(Character):
    def __init__(self, name):
        Character.__init__(self, name)

class Wakanda(Character):
    def __init__(self, name):
        Character.__init__(self, name)



def define_characters():
    """
    Using at least two different types of new classes,
    and create a list of at least 3 characters

    Use your name for one of the groups
    (i.e., decide if you want to be a Gardian, Avenger, Wakanda, ...)

    Don't over think, just prove you can create different instances.

    :return: a list of characters
    """
    chars = [Guardian("Mantis"), Guardian("Andrew"), Avenger("Riley")]
    return chars


if __name__ == "__main__":

    characters = define_characters()

    for char in characters:
        print(char)