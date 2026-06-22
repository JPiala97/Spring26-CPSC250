class Burger():
    def __init__(self, name, toppings):
        self.name = name
        self.toppings = toppings

    def funct(self):
        print(self.name)

    def __str__(self):
        return f'{self.name} : {self.toppings}'

if __name__ == "__main__":
    cheeseburger = Burger("Cheeseburger", "American Cheese")
    print(cheeseburger)
            
    print()

    breakfast_burger = Burger("Breakfast Burger", ["Cheddar Cheese", "Egg", "Bacon"])
    print(breakfast_burger)





