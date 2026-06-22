from given.office_item import OfficeItem


class OfficeConsumable(OfficeItem):
    """
    Class for consumable office items, derived from OfficeItem.
    """
    def __init__(self, price):
        super().__init__(price)