"""
Put your class definition to hold element data here.
"""

class Element:

    __NEUTRON_KG_PER_MOL = 1.007420893
    __PROTON_KG_PER_MOL = 1.007420170
    __ELECTRON_KG_PER_MOL = 0.000548658

    def __init__(self, symbol, name, np, nn, ne):

        self.__symbol = symbol
        self.__name = name
        self.__np = np
        self.__nn = nn
        self.__ne = ne

    def atomic_mass(self):
        return self.np * Element.__PROTON_KG_PER_MOL + self.ne * Element.__ELECTRON_KG_PER_MOL + self.nn * Element.__NEUTRON_KG_PER_MOL


    def __str__(self):
        return f"{self.symbol}, {self.name}, {self.atomic_mass():.5f} kg/mo"

    def __lt__(self, other):
        return self.atomic_mass() < other.atomic_mass()


