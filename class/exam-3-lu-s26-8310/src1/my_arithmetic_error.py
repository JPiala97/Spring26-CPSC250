
class MyArithmeticError(ArithmeticError):
    def __init__(self, value):
        self.value = value

