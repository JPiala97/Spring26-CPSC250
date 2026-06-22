from given.office_non_consumable import OfficeNonConsumable


class Stapler(OfficeNonConsumable):
    """
    Class representing a Stapler, derived from OfficeNonConsumable.
    """
    def __init__(self, price, age, purchase_year, warranty_years):
        super().__init__(price, purchase_year, warranty_years)
        self.age = age
        self.purchase_year = purchase_year
        self.warranty_years = warranty_years