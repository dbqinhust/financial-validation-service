import unittest

from validation import balance_sheet_difference, validate_balance_sheet


class ValidateBalanceSheetTests(unittest.TestCase):
    def test_balanced_sheet(self):
        self.assertTrue(validate_balance_sheet(100, 60, 40))

    def test_unbalanced_sheet(self):
        self.assertFalse(validate_balance_sheet(100, 60, 30))

    def test_negative_equity_is_allowed(self):
        self.assertTrue(validate_balance_sheet(100, 120, -20))


class BalanceSheetDifferenceTests(unittest.TestCase):
    def test_balanced_sheet_has_no_difference(self):
        self.assertEqual(balance_sheet_difference(100, 60, 40), 0)

    def test_assets_exceed_liabilities_and_equity(self):
        self.assertEqual(balance_sheet_difference(100, 60, 30), 10)

    def test_liabilities_and_equity_exceed_assets(self):
        self.assertEqual(balance_sheet_difference(100, 60, 50), -10)


if __name__ == "__main__":
    unittest.main()
