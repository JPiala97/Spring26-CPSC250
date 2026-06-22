from src.Base_Class import Student

class Commuter(Student):
    def __init__(self, name, age, car, distance):
        super().__init__(name, age)
        self.car = car
        self.distance = distance

    def __str__(self):
        return f"{self.name} {self.age} {self.car} {self.distance}"

class Resident(Student):
    def __init__(self, name, age, hall, room):
        super().__init__(name, age)
        self.hall = hall
        self.room = room

    def __str__(self):
        return f"{self.name} {self.age} {self.hall} {self.room}"

    