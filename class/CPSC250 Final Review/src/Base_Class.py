

class Student:   # Defines a class
    #self refers to the current objects
    def __init__(self, name, age, score): #Constructor, runs when object is created
        self.name = name  # Attribute (data stored in object)
        self.age = age
        self.score = score

    def __str__(self):
        return f"{self.name} {self.age} {self.score}"


class Tool:
    def __init__(self, name):
        self.name = name

class Hammer(Tool):
    def __init__(self, name, weight):
        Tool.__init__(self, name)
        self.weight = weight


    def __str__(self):
        return f"My tool is a {self.name}, it weighs {self.weight} pounds."


class A:
    def speak(self):
        return "A speaks"
class B(A):
    def speak(self):
        return "B speaks"
class C(A):
    def speak(self):
        return "C speaks"
class D(B, C):
    pass



if __name__ == "__main__":
    tool = Hammer("Hammer", 50)
    print(tool)
    print(D().speak())
    print(75 * "-")
    print(f'A class is "{A().speak()}"')
    print(f'B class is "{B().speak()}"')
    print(f'C class is "{C().speak()}"')


    print(f" A MRO is {A.__mro__}")
    print(f" B MRO is {B.__mro__}")
    print(f" C MRO is {C.__mro__}")
    print(f" D MRO is {D.__mro__}")