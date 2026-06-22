class Vehicle:

    def __init__(self, make, model, color, max_speed):
        self.make = make
        self.model = model
        self.color = color
        self.max_speed = max_speed

    def __str__(self):
        return f"{self.make} {self.model} goes {self.max_speed} mph"

    def __lt__(self, other):

        if type(self) == type(other):
            return self.max_speed < other.max_speed

        return self.__class__ < other.__class__




class Car(Vehicle):

    def __init__(self, make, model, color, max_speed, num_wheels):
        super().__init__(make, model, color, max_speed)
        self.num_wheels = num_wheels

    def make_sound(self):
        print(f" {self.make} goes Vroom")



class Airplane(Vehicle):

    def __init__(self, make, model, color, max_speed, food):
        super().__init__(make, model, color, max_speed)
        try:
            if food == "Pasta":
                raise ValueError
        except ValueError:
            print("Pasta is not allowed on this airplane")

        self.food = food


    def airplane_food(self):
        print(f"Whats the deal with airplane {self.food}")

    def __str__(self):
        return f"{self.make} {self.model} goes {self.max_speed} knots"




if __name__ == "__main__":

    car1 = Car("Volvo", "C70", "Black", 140, 4)

    plane1 = Airplane("Boeing", "757", "White", 470, "Pasta")

    print(car1)
    print(plane1)
    plane1.airplane_food()