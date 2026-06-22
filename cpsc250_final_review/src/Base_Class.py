

class Student:   # Defines a class
    #self refers to the current objects
    def __init__(self, name, age, score): #Constructor, runs when object is created
        self.name = name  # Attribute (data stored in object)
        self.age = age
        self.score = score

    def __str__(self):
        return f"{self.name} {self.age} {self.score}"

