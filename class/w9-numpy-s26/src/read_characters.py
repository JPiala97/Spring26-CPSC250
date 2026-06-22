
import csv
from src.game import *


def read_characters_from_file(file_path):
    """
    Read characters from file and return a list of Humanoid instances
    """
    classes = []

    pass


if __name__ == '__main__':

    characters = read_characters_from_file("data/characters.csv")
    for char in characters:
        print(char)
