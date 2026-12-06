def calculate_total(values):
    return sum(values)


def validate_balance_sheet(assets, liabilities, equity):
    return assets == liabilities + equity


def balance_sheet_difference(assets, liabilities, equity):
    return assets - liabilities - equity
