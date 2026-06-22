# test_menu.py
import os
import unittest

# Try to import from 'pizza.py' (as per README deliverables). Adjust if your file is named differently.
try:
    from src.pizza_shop import get_menu
except ImportError as e:
    raise SystemExit("Could not import get_menu from pizza_shop.py. "
                     "Make sure your solution is in pizza_shop.py") from e


def _find_menu_path():
    """
    Find data/menu.txt relative to this test file.
    Supports running tests from project root or tests/ subdir.
    """
    here = os.path.dirname(__file__)
    candidates = [
        os.path.join(here, "data", "menu.txt"),
        os.path.join(here, "..", "data", "menu.txt"),
    ]
    for p in candidates:
        if os.path.isfile(p):
            return os.path.abspath(p)
    raise FileNotFoundError("Could not find data/menu.txt. "
                            "Expected at ./data/menu.txt relative to the test file.")


class TestMenuBasics(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.menu_path = _find_menu_path()
        cls.menu = get_menu(cls.menu_path)
        # Normalize keys to lowercase for comparisons
        cls.menu_lower_map = {name.lower(): (name, pizza) for name, pizza in cls.menu.items()}

        # Update this list if you change the menu file.
        # This matches the latest menu we discussed (11 named + BYO = 12 total).
        cls.expected_names = {
            "Margherita",
            "Pepperoni",
            "BBQ Chicken",
            "Hawaiian",
            "Veggie Delight",
            "Meat Lovers",
            "White Pizza",
            "Buffalo Chicken",
            "Supreme",
            "Four Cheese",
            "Pesto Veggie",
            "BYO",
        }
        cls.expected_lower = {n.lower() for n in cls.expected_names}

    def test_count_matches_expected(self):
        """Ensure we loaded exactly the pizzas present in the file (case-insensitive by name)."""
        loaded_lower = set(self.menu_lower_map.keys())
        self.assertEqual(
            loaded_lower,
            self.expected_lower,
            msg=f"Loaded names (lowercased) differ from expected.\n"
                f"Missing: {self.expected_lower - loaded_lower}\n"
                f"Extra: {loaded_lower - self.expected_lower}"
        )
        # Also assert raw count equality
        self.assertEqual(len(self.menu), len(self.expected_names))

    def test_all_expected_names_present(self):
        """Check each expected name is present regardless of casing."""
        for expected in self.expected_names:
            self.assertIn(
                expected.lower(),
                self.menu_lower_map,
                msg=f"Expected pizza '{expected}' not found (case-insensitive)."
            )

    def test_not_a_list_or_dict(self):
        """Check each item is object but not list or dictionary."""
        for key, item in self.menu.items():
            if isinstance(item, (list, tuple, dict)):
                self.fail(f"Value for {key} must be class instance not list, tuple, or dictionary")

if __name__ == "__main__":
    unittest.main()
