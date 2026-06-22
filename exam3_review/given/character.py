class Character:
    """
    Class to hold character data
    """
    def __init__(self, name):
        self._name = name

    def __str__(self):
        return f"{self.__class__.__name__},{self._name}"

    def __lt__(self, other):
        # Sort by class type, then by name

        if type(self) != type(other):
            return self.__class__.__name__ < other.__class__.__name__
        else:
            return self._name < other._name