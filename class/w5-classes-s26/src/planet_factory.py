import csv
import os
from src.planet import Planet


def generate_planet_list(file_path):
    """
    Read in the data from data/planets.txt (ignoring comment lines)
    construct a list of Planet instances and return the list of planets.
    When reading in the file ignore lines that start with '#' as they are comment lines.

    :param file_path:
    :return planets: Return a list of planet objects
    """

    planets = []

    with open(file_path, 'rt') as fin:
        reader = csv.reader(fin, delimiter=",")
        for line in reader:
            if line[0].startswith('#'):
                continue
            name = line[0]
            radius = 1000.0 * float(line[1]) / 2.0
            mass = float(line[2])
            planets.append(Planet(name, radius, mass))
    return planets


if __name__ == '__main__':
    file_path = os.path.join("data", "planets.txt")
    planets = generate_planet_list(file_path)

    print("Look a list of planet objects: ")
    print(planets)

    print("\n\nPlanet data:")
    for planet in planets:
        print(planet.get_density(), end=",")
