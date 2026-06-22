from given.office_consumable import OfficeConsumable


class Notebook(OfficeConsumable):
    """
    Class representing a Notebook, derived from OfficeConsumable.
    """
    def __init__(self, price):
        super().__init__(price)