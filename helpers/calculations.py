
def calculate_expected_balance(
    initial_balance: int,
    amount: int
) -> int:
    return initial_balance - amount


def calculate_transfer_out_amount(amount: int) -> int:
    return -amount


def calculate_transfer_in_balance(amount: int) -> int:
    return amount


def calculate_credit_balance(amount: int) -> int:
    return -amount
