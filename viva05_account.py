"""Money checks for a wallet."""


def check_deposit(amount):
    """Return the amount if it can be deposited."""
    if amount <= 0:
        raise Exception("deposit must be positive")
    return amount


def check_withdraw(balance, amount):
    """Return the new balance after taking money out."""
    if amount > balance:
        raise Exception("not enough money")
    return balance - amount
