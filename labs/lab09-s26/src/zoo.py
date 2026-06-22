"""
Start design here before coding -

Apply appropriate imports: csv, os, etc

Create class Animal
    With the following attributes:
        First_name
        Middle_name
        Last_name
        Species
        Age

    __str__(method)
        return "formatted output of the attribute's string"

Create Subclass(Animal) -> (Subclasses: Mammal, Bird, Reptile)
    Attributes for subclasses:
        Base class.__init__
        __str__(method)
            return f"formatted output of the attribute string"

Function_to_open() .txt file w/ a with statement as csvfile
    empty list = []
    with open file via csv.reader 
    for loop in main_code:
        Exceptions, Parsing, and Conditionals....
        .........
        .........
        .........

Function_to_write() .txt file w/ a with statement as csvfile
    empty list = []
    with open file via csvwriter
    for loop in main_code:
        Conditionals and isinstance()
        ........
        ........

Main():
    access_data_file via os.path.join("data", "file_name.csv")
    name_variable = Function_to_open(access_data_file)

    for content in loop:
        print(to output and read the file)
"""

import os
import csv



class Animal:
    def __init__(self, first_name, middle_name, last_name, species, age):
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        self.species = species
        self.age = age

    def __str__(self):
        return f"{self.first_name}\t{self.middle_name}\t{self.last_name}\t{self.species}\t{self.age}"

class Mammal(Animal):
    def __init__(self, category, first_name, middle_name, last_name, species, age, diet):
        super().__init__(first_name, middle_name, last_name, species, age)
        self.category = category
        self.diet = diet

    def __str__(self):
        return f"{super().__str__()}\tCategory: {self.category}\tDiet: {self.diet}"


class Reptile(Animal):
    def __init__(self, category, first_name, middle_name, last_name, species, age, region):
        super().__init__(first_name, middle_name, last_name, species, age)
        self.category = category
        self.region = region

    def __str__(self):
        return f"{super().__str__()}\tCategory: {self.category}\tRegion: {self.region}"


class Bird(Animal):
    def __init__(self,  category, first_name, middle_name,last_name, species, age, wing_span_meters):
        super().__init__(first_name, middle_name, last_name, species, age)
        self.category = category
        self.wing_span_meters = wing_span_meters

    def __str__(self):
        return f"{super().__str__()}\tCategory: {self.category}\tWing span: {self.wing_span_meters}"

def load_zoo_data(file_path):

    zoo_animals = []

    with open(file_path, 'rt') as file:
        reader = csv.reader(file, delimiter='\t')

        for row in reader:

            try:
                category = row[0].strip()
                last_name = row[1].strip()
                first_name = row[2].strip()
                middle_name= row[3].strip()
                species = row[4].strip()
                age = int(row[5].strip())
                extra = row[6].strip()

                if age < 0:
                    raise ValueError("Age cannot be negative")

                """Conditional sorts out between Mammal, Reptile, or Bird"""
                if category == "Mammal":
                    diet = extra
                    if diet not in ["Carnivore", "Herbivore", "Omnivore"]:
                        raise ValueError("Diet format invalid")
                    zoo_animals.append(Mammal(category, first_name, middle_name, last_name, species, age, diet))

                elif category == "Reptile":
                    region = extra
                    if region not in ["Rainforest", "Savannah", "Desert", "Mountain", "Wetlands"]:
                        raise ValueError("Invalid region")
                    zoo_animals.append(Reptile(category, first_name, middle_name, last_name, species, age, region))

                elif category == "Bird":
                    wing_span_meters = float(extra)
                    if wing_span_meters <= 0:
                        raise ValueError("Wing span cannot be negative")
                    zoo_animals.append(Bird(category, first_name, middle_name, last_name, species, age, wing_span_meters))

                else:
                    raise ValueError(f'{category} Is an invalid category')

            except Exception as e:
                print(f"Invalid row {row}, due to error: {e}")

        return zoo_animals

def get_mammals(zoo_list):
    mammals = []
    for zoo in zoo_list:
        if isinstance(zoo, Mammal):
            mammals.append(zoo)
    return mammals

def get_reptiles(zoo_list):
    reptiles = []
    for zoo in zoo_list:
        if isinstance(zoo, Reptile):
            reptiles.append(zoo)
    return reptiles

def get_bird(zoo_list):
    bird = []
    for zoo in zoo_list:
        if isinstance(zoo, Bird):
            bird.append(zoo)
    return bird


def write_zoo_data(zoo_animals, file_path):

    with open(file_path, 'wt', newline='') as file:
        writer = csv.writer(file, delimiter='\t')
        writer.writerow(["LastName", "FirstName", "Species", "Age", "Category", "Extra"])

        for zoo in zoo_animals:

            row = [
                zoo.last_name,
                zoo.first_name,
                zoo.middle_name,
                zoo.species,
                zoo.age

            ]

            if isinstance(zoo, Mammal):
                row += ['Mammal', zoo.diet]
            elif isinstance(zoo, Reptile):
                row += ['Reptile', zoo.region]
            elif isinstance(zoo, Bird):
                row += ['Bird', zoo.wing_span_meters]

            writer.writerow(row)

if __name__ == "__main__":

    zoo_file_path = os.path.join("data", "zoo_demo.txt")

    zoo_data = load_zoo_data(zoo_file_path)

    output_file_path = os.path.join("data", "zoo_output.csv")
    write_zoo_data(zoo_data, output_file_path)

    for zoo in zoo_data:
        print(zoo)










