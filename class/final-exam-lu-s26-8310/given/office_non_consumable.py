from given.office_item import OfficeItem


class OfficeNonConsumable(OfficeItem):
    """
    Class for non-consumable office items, derived from OfficeItem.
    These items are durable and typically require maintenance rather than replacement.
    """

    def __init__(self, price, purchase_year, warranty_years=1):
        super().__init__(price)
        self.warranty_years = warranty_years
        self.purchase_year = purchase_year

    def check_warranty(self, current_year):
        """
        Check if the non-consumable item is still under warranty.
        """
        return self.purchase_year + self.warranty_years >= current_year

    def __str__(self):
        return f"{self.__class__.__name__} ({self.purchase_year}) Warranty: {self.warranty_years} years)"
