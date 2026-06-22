import unittest

from src2 import program2

import random
from given.calculator import Calculator
from given.notebook import Notebook
from given.stapler import Stapler
from given.pen import Pen
from given.office_consumable import OfficeConsumable
from given.office_non_consumable import OfficeNonConsumable


class TestProgram2(unittest.TestCase):

    def setUp(self):
        items = [Notebook, Pen, Calculator, Stapler]
        self.counts = [random.randint(2,10) for i in range(len(items))]
        self.total_costs = len(items)*[0.0]
        self.inventory = []

        for i, type in enumerate(items):
            for cnt in range(self.counts[i]):
                price = int(random.uniform(0.99, 10.99)*100)/100.0
                self.total_costs[i] += price
                #print("price = ", price)
                if issubclass(type, OfficeConsumable):
                    self.inventory.append(type(price))
                elif issubclass(type, OfficeNonConsumable):
                    purchase_year = random.randint(2020, 2025)
                    warranty_years = random.randint(1, 5)
                    self.total_costs[i] += warranty_years*price
                    #print("purchase_year = ", purchase_year)
                    #print("warranty_years = ", warranty_years)
                    self.inventory.append(type(price, purchase_year, warranty_years))
                # self.inventory.append(type(price))

        self.total_bread = sum(self.total_costs[:2])

    def test_laser_printer_exists(self):
        try:
            from src2.laser_printer import LaserPrinter
        except:
            self.fail("Could not find LaserPrinter")

    def test_laser_printer_is_office_non_consumable(self):
        from src2.laser_printer import LaserPrinter
        self.assertTrue(issubclass(LaserPrinter, OfficeNonConsumable), msg="LaserPrinter must inherit OfficeNonConsumable")

    def test_laser_printer_complete(self):
        from src2.laser_printer import LaserPrinter
        try:
            printer = LaserPrinter(100.0, 2022, 3)
        except Exception as e:
            self.fail("LaserPrinter constructor raised an exception")
        self.assertIsInstance(printer, LaserPrinter, msg="LaserPrinter constructor must return a LaserPrinter object")
        self.assertIsInstance(printer, OfficeNonConsumable, msg="LaserPrinter constructor must return a LaserPrinter object")
        self.assertAlmostEqual(100.0, printer.per_unit_cost(), msg="LaserPrinter must have per unit cost")
        self.assertEqual(2022, printer.purchase_year, msg="LaserPrinter must have purchase year")
        self.assertEqual(3, printer.warranty_years, msg="LaserPrinter must have warranty years")

    def test_prepare_office_inventory_is_not_empty(self):
        inventory = program2.prepare_office_inventory()
        self.assertIsNotNone(inventory, msg="must return a list")
        self.assertIsInstance(inventory, list, msg="must return a list")

    def test_prepare_office_inventory_has_items(self):
        inventory = program2.prepare_office_inventory()
        self.assertIsNotNone(inventory, msg="must return a list")
        self.assertIsInstance(inventory, list, msg="must return a list")
        self.assertTrue(len(inventory) > 2, msg="must return a list with some data")

    def test_prepare_office_inventory_exact(self):
        inventory = program2.prepare_office_inventory()
        self.assertIsNotNone(inventory, msg="must return a list")
        self.assertIsInstance(inventory, list, msg="must return a list")
        self.assertTrue(len(inventory) > 2, msg="must return a list with some data")
        self.assertEqual(4, len(inventory), msg="must return exactly 4 items")
        n_staplers = sum([1 for item in inventory if isinstance(item, Stapler)])
        n_pens = sum([1 for item in inventory if isinstance(item, Pen)])
        n_calculators = sum([1 for item in inventory if isinstance(item, Calculator)])
        n_notebooks = sum([1 for item in inventory if isinstance(item, Notebook)])
        self.assertEqual(1, n_staplers, msg="must return exactly 1 Stapler")
        self.assertEqual(1, n_pens, msg="must return exactly 1 Pen")
        self.assertEqual(1, n_calculators, msg="must return exactly 1 Calculator")
        self.assertEqual(1, n_notebooks, msg="must return exactly 1 Notebook")

    def test_get_consumable_costs0(self):
        cost = float(program2.calculate_consumable_costs(self.inventory))
        self.assertIsNotNone(cost, msg="must return cost")
        self.assertIsInstance(cost, float, msg="must return number cost")
        self.assertAlmostEqual(self.total_costs[0]+self.total_costs[1], cost, msg="must return total cost of all consumable items")

    def test_get_consumable_costs_no_consumables(self):
        inventory = [Stapler(6.50, 2024, 2)]
        cost = float(program2.calculate_consumable_costs(inventory))
        self.assertIsNotNone(cost, msg="must return cost")
        self.assertIsInstance(cost, float, msg="must return number cost")
        self.assertAlmostEqual(0.0, cost, msg="must return total cost of all consumable items")

    def test_get_consumable_costs_shuffled(self):
        inventory = self.inventory.copy()
        random.shuffle(inventory)
        cost = float(program2.calculate_consumable_costs(inventory))
        self.assertIsNotNone(cost, msg="must return cost")
        self.assertIsInstance(cost, float, msg="must return number cost")
        self.assertAlmostEqual(self.total_costs[0]+self.total_costs[1], cost, msg="must return total cost of all consumable items")



if __name__ == '__main__':
    unittest.main()
