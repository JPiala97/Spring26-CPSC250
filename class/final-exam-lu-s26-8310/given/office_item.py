class OfficeItem:
    """
    Base class for all office items.
    """
    def __init__(self, price):
        self.price = price

    def per_unit_cost(self):
        """
        Return the price per unit of the office item.
        """
        return self.price

    def __str__(self):
        return f'{self.__class__.__name__} ${self.price:.2f}'