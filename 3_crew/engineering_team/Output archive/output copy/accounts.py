class Account:
    def __init__(self, username: str, initial_deposit: float) -> None:
        if initial_deposit <= 0:
            raise ValueError('Initial deposit must be greater than zero.')
        self.username = username
        self.balance = initial_deposit
        self.holdings = {}
        self.transactions = []
        self.initial_deposit = initial_deposit

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError('Deposit amount must be greater than zero.')
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError('Withdrawal amount must be greater than zero.')
        if self.balance - amount < 0:
            raise ValueError('Insufficient funds for withdrawal.')
        self.balance -= amount

    def buyShares(self, symbol: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError('Quantity must be greater than zero.')
        share_price = get_share_price(symbol)
        total_cost = share_price * quantity
        if total_cost > self.balance:
            raise ValueError('Insufficient funds to buy shares.')
        self.balance -= total_cost
        if symbol in self.holdings:
            self.holdings[symbol] += quantity
        else:
            self.holdings[symbol] = quantity
        self.transactions.append({'action': 'buy', 'symbol': symbol, 'quantity': quantity})

    def sellShares(self, symbol: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError('Quantity must be greater than zero.')
        if symbol not in self.holdings or self.holdings[symbol] < quantity:
            raise ValueError('Insufficient shares to sell.')
        share_price = get_share_price(symbol)
        total_revenue = share_price * quantity
        self.balance += total_revenue
        self.holdings[symbol] -= quantity
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
        self.transactions.append({'action': 'sell', 'symbol': symbol, 'quantity': quantity})

    def getPortfolioValue(self) -> float:
        total_value = 0.0
        for symbol, quantity in self.holdings.items():
            total_value += get_share_price(symbol) * quantity
        return total_value

    def getProfitLoss(self) -> float:
        current_value = self.getPortfolioValue()
        return current_value - self.initial_deposit

    def getHoldings(self) -> dict:
        return self.holdings.copy()

    def getTransactions(self) -> list:
        return self.transactions.copy()


def get_share_price(symbol: str) -> float:
    prices = {
        'AAPL': 150.0,
        'TSLA': 700.0,
        'GOOGL': 2800.0
    }
    return prices.get(symbol, 0.0)