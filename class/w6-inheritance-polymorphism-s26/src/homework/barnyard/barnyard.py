from src.homework.barnyard.farm_animal import FarmAnimal
from src.homework.barnyard.hen import Hen
from src.homework.barnyard.rooster import Rooster
from src.homework.barnyard.duck import Duck
from src.homework.barnyard.goat import Goat
from src.homework.barnyard.cow import Cow


def get_barnyard():
    """
    Return a list of animals as described in README
    :return : list of animal instances
    """


def get_layers(animals):
    """
    Given list of animals, return ones that can lay eggs
    :param animals: list of animal instances
    :return : list of "layers"
    """

def get_roosters(animals):
    """
    Given list of animals, return ones that are roosters
    :param animals: list of animal instances
    :return : list of rooster instances
    """


def listen(animals):
    """
    Given list of animals, return list of sounds they make
    :param animals: list of animal instances
    :return : list of sounds
    """


if __name__ == '__main__':

    animals = get_barnyard()
    print("All animals:",[str(ani) for ani in animals])
    print(" listen: ",listen(animals))
    print(" Laying hens:", [str(ani) for ani in get_layers(animals)])
    print(" Roosters: ",[str(ani) for ani in get_roosters(animals)])
