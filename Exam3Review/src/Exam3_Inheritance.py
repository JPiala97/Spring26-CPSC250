
class Animal:
    def __init__(self, name, age, sex, weight):
        self.name = name
        self.age = age
        self.sex = sex
        self.weight = weight

    def __str__(self):
        return f"{self.name} is {self.age} years old. A {self.weight}lbs {self.sex}"

    def speak(self):
        print("Some generic sound")

class Dog(Animal):
    def __init__(self, name, age, sex, weight):
        super().__init__(name, age, sex, weight)

    def speak(self):
        print("Woof!")



class Cat(Animal):
    def __init__(self, name, age, sex, weight):
        super().__init__(name, age, sex, weight)

    def speak(self):
        print("Meow!")


def make_list():
    animals = [
        Dog("Buddy", 3, "Male", 20),
        Cat("Whiskers", 2, "Female", 10),
        Animal("Generic", 5, "Male", 15)
    ]

    for animal in animals:
        animal.speak()
        print(animal)

if __name__ == "__main__":
    make_list()