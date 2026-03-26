"""
Name: Lucas Justiniano
Date: 03/25/2026
Assignment: Week 4 PA - Account Balance Calculations

Main application file.
This program asks the user for a starting balance and then allows the user
to enter credit or debit amounts until 0 is entered to quit. It uses
exception handling to handle invalid numeric input and a user-defined
exception when a debit would cause the account balance to go negative.
"""

class NegativeBalanceError(Exception):
    """Raised when a debit would make the account balance negative."""
    pass


def main():
    print("Lucas Justiniano - Week 4 PA Account Balance Calculations")
    print()

    # get starting balance
    balance = float(input("Please enter the starting balance: "))

    while True:
        try:
            amount = float(input("Please enter a credit or debit amount (0 to quit): "))

            # exit condition
            if amount == 0:
                break

            # user-defined exception
            if balance + amount < 0:
                raise NegativeBalanceError("Amount entered will cause account to be negative.")

            # update balance
            balance += amount
            print(f"The updated balance is: {balance:.2f}")
            print()

        except NegativeBalanceError as e:
            print(f"{type(e).__name__}: {e}")
            print()

        except ValueError as e:
            print(f"{type(e).__name__}: {e}")
            print("Please enter a numeric value.")
            print()

    # final balance
    print(f"The updated balance is: {balance:.2f}")


if __name__ == "__main__":
    main()