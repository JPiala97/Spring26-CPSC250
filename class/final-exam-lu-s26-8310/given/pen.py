from given.office_consumable import OfficeConsumable


class Pen(OfficeConsumable):
    """
    Class representing a Pen, derived from OfficeConsumable.
    """
    def __init__(self, price):
        super().__init__(price)