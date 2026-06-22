import unittest
import copy
from src.grades import calc_grade, letter_grade

WEIGHTS = {
    # If you are looking at this, then good for you looking at unit tests!
    "weekly": 0.20, "zybooks": 0.10, "exam1": 0.10, "exam2": 0.175, "exam3": 0.175, "final": 0.25,
}


class TestGrades(unittest.TestCase):
    """
    Test Class for grades.py methods
    """

    def setUp(self):
        # A solid, internally-consistent base dictionary
        self.base = {
            "weekly": [100, 90, 80],     # avg = 90
            "zybooks": [100, 100, 80],   # avg = 93.333...
            "exam1": 88,
            "exam2": 91,
            "exam3": 86,
            "final": 93,
        }

    def test_calc_grade_happy_path(self):
        """Weighted average with lists for weekly/zybooks and numbers for exams."""
        g = calc_grade(self.base)
        # Expected manual computation:
        expected = (
            WEIGHTS["weekly"] * (100 + 90 + 80) / 3
            + WEIGHTS["zybooks"] * (100 + 100 + 80) / 3
            + WEIGHTS["exam1"] * 88
            + WEIGHTS["exam2"] * 91
            + WEIGHTS["exam3"] * 86
            + WEIGHTS["final"] * 93
        )
        self.assertAlmostEqual(g, expected, places=6)

    def test_calc_grade_accepts_scalar_or_list(self):
        """weekly/zybooks can be scalar or list with the same average effect."""
        data_list = copy.deepcopy(self.base)
        data_scalar = copy.deepcopy(self.base)
        # Replace lists with their averages
        data_scalar["weekly"] = [sum(self.base["weekly"]) / len(self.base["weekly"])]
        data_scalar["zybooks"] = [sum(self.base["zybooks"]) / len(self.base["zybooks"])]
        self.assertAlmostEqual(calc_grade(data_list), calc_grade(data_scalar), places=6)

    def test_letter_grade_bands_and_modifiers(self):
        """
        Verify base letters and +/- rules:
          minus:  x0.0–x2.999
          plain:  x3.0–x6.999
          plus:   x7.0–x9.999
        No +/- for F; 100 -> A+.
        """
        cases = [
            # F range
            (0.0, "F"),
            (59.99, "F"),
            # D band 60–69
            (60.0, "D-"),
            (63.0, "D"),
            (66.999, "D"),
            (67.0, "D+"),
            (69.999, "D+"),
            # C band 70–79
            (70.0, "C-"),
            (73.0, "C"),
            (76.999, "C"),
            (77.0, "C+"),
            (79.999, "C+"),
            # B band 80–89
            (80.0, "B-"),
            (83.0, "B"),
            (86.999, "B"),
            (87.0, "B+"),
            (89.999, "B+"),
            # A band 90–100
            (90.0, "A-"),
            (93.0, "A"),
            (96.999, "A"),
            (97.0, "A+"),
            (99.999, "A+"),
            (100.0, "A+"),  # special case
        ]
        for score, expected in cases:
            with self.subTest(score=score):
                self.assertEqual(letter_grade(score), expected)

    def test_letter_grade_clamps_input(self):
        """Out-of-range numeric input should be clamped before letter mapping."""
        self.assertEqual(letter_grade(1000), "A+")
        self.assertEqual(letter_grade(-42), "F")

    def test_end_to_end_sample(self):
        """Compute a realistic overall then convert to a letter grade."""
        data = {
            "weekly": [95, 92, 96, 94, 93],
            "zybooks": [98, 100, 95, 96, 97],
            "exam1": 93,
            "exam2": 92,
            "exam3": 94,
            "final": 91,
        }
        overall = calc_grade(data)
        # Sanity: should be in the A range
        self.assertTrue(90.0 <= overall <= 100.0)
        self.assertIn(letter_grade(overall), {"A-", "A", "A+"})

    def test_end_to_end_sample2(self):
        """Compute a realistic overall then convert to a letter grade."""
        data = {
            "weekly": [72, 70, 74, 69, 71],
            "zybooks": [75, 72, 70, 73, 74],
            "exam1": 70,
            "exam2": 68,
            "exam3": 71,
            "final": 69,
        }
        overall = calc_grade(data)
        # Sanity: should be in the C range
        self.assertTrue(70.0 <= overall < 80.0)

    def test_end_to_end_sample2b(self):
        """Compute a realistic overall then convert to a letter grade."""
        data = {
            "weekly": [72, 70, 74, 69, 71],
            "zybooks": [75, 72, 70, 73, 74],
            "exam1": 70,
            "exam2": 68,
            "exam3": 71,
            "final": 69,
        }
        overall = calc_grade(data)
        # Sanity: should be in the A range
        self.assertTrue(70.0 <= overall < 80.0)
        self.assertEqual(letter_grade(overall), "C-")

if __name__ == "__main__":
    unittest.main()
