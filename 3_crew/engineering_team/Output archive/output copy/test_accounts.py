import unittest
from accounts import Account

class TestAccount(unittest.TestCase):
    def setUp(self):
        self.account = Account('test_user', 1000.0)

    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 1000.0)

    def test_deposit(self):
        self.account.deposit(500.0)
        self.assertEqual(self.account.balance, 1500.0)
        with self.assertRaises(ValueError):
            self.account.deposit(-100.0)

    def test_withdraw(self):
        self.account.withdraw(300.0)
        self.assertEqual(self.account.balance, 700.0)
        with self.assertRaises(ValueError):
            self.account.withdraw(800.0)
        with self.assertRaises(ValueError):
            self.account.withdraw(-100.0)

    def test_buy_shares(self):
        self.account.buyShares('AAPL', 2)
        self.assertEqual(self.account.balance, 700.0)
        self.assertEqual(self.account.holdings['AAPL'], 2)
        with self.assertRaises(ValueError):
            self.account.buyShares('AAPL', 10)
        with self.assertRaises(ValueError):
            self.account.buyShares('AAPL', -1)

    def test_sell_shares(self):
        self.account.buyShares('AAPL', 2)
        self.account.sellShares('AAPL', 1)
        self.assertEqual(self.account.balance, 850.0)
        self.assertEqual(self.account.holdings['AAPL'], 1)
        with self.assertRaises(ValueError):
            self.account.sellShares('AAPL', 2)
        with self.assertRaises(ValueError):
            self.account.sellShares('AAPL', -1)

    def test_get_portfolio_value(self):
        self.account.buyShares('AAPL', 2)
        self.assertEqual(self.account.getPortfolioValue(), 300.0)

    def test_get_profit_loss(self):
        self.account.buyShares('AAPL', 2)
        self.assertEqual(self.account.getProfitLoss(), -700.0)

    def test_get_holdings(self):
        self.account.buyShares('AAPL', 3)
        self.assertEqual(self.account.getHoldings(), {'AAPL': 3})

    def test_get_transactions(self):
        self.account.deposit(100.0)
        self.account.withdraw(50.0)
        self.account.buyShares('TSLA', 1)
        self.assertEqual(len(self.account.getTransactions()), 3)

if __name__ == '__main__':
    unittest.main()