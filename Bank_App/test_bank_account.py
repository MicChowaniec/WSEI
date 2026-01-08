import unittest
from bank_account import BankAccount

class TestBankAccount(unittest.TestCase):

    def test_initial_balance(self):
        account = BankAccount(100)
        self.assertEqual(account.get_balance(), 100)

    def test_deposit(self):
        account = BankAccount()
        account.deposit(50)
        self.assertEqual(account.get_balance(), 50)

    def test_withdraw(self):
        account = BankAccount(100)
        account.withdraw(40)
        self.assertEqual(account.get_balance(), 60)

    def test_deposit_invalid_amount(self):
        account = BankAccount()
        with self.assertRaises(ValueError):
            account.deposit(0)

        with self.assertRaises(ValueError):
            account.deposit(-10)

    def test_withdraw_invalid_amount(self):
        account = BankAccount(100)
        with self.assertRaises(ValueError):
            account.withdraw(0)

        with self.assertRaises(ValueError):
            account.withdraw(-20)

    def test_withdraw_insufficient_funds(self):
        account = BankAccount(50)
        with self.assertRaises(ValueError):
            account.withdraw(100)

    def test_negative_initial_balance(self):
        with self.assertRaises(ValueError):
            BankAccount(-100)


if __name__ == "__main__":
    unittest.main()
