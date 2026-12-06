import unittest

from validation import validate_balance_sheet


class ValidateBalanceSheetTests(unittest.TestCase):
    def test_balanced_sheet(self):
        self.assertTrue(validate_balance_sheet(100, 60, 40))

    def test_unbalanced_sheet(self):
        self.assertFalse(validate_balance_sheet(100, 60, 30))

    def test_negative_equity_is_allowed(self):
        self.assertTrue(validate_balance_sheet(100, 120, -20))


if __name__ == "__main__":
    unittest.main()
