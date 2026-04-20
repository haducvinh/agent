# Module: accounts.py

## Class: Account

The `Account` class represents a user's trading account. It handles account creation, funds management, transactions, and portfolio management.

### Attributes:
- `username` (str): The name of the user.
- `balance` (float): The available balance in the account.
- `holdings` (dict): A dictionary that stores the number of shares owned for each stock symbol (e.g., `{'AAPL': 10, 'TSLA': 5}`).
- `transactions` (list): A list of transactions made by the user, where each transaction is recorded as a dictionary containing details like action type (buy/sell), symbol, quantity, and timestamp.
- `initial_deposit` (float): The initial amount deposited when creating the account.

### Methods:

#### `__init__(self, username: str, initial_deposit: float) -> None`
- Constructor to create an account with a specified username and an initial deposit.
- Raises a ValueError if `initial_deposit` is less than or equal to zero.

#### `deposit(self, amount: float) -> None`
- Function for depositing funds into the account.
- Raises a ValueError if `amount` is less than or equal to zero.

#### `withdraw(self, amount: float) -> None`
- Function for withdrawing funds from the account.
- Raises a ValueError if `amount` is less than or equal to zero, or if it will leave the balance negative.

#### `buyShares(self, symbol: str, quantity: int) -> None`
- Function to record the buying of shares.
- Uses `get_share_price(symbol)` to check the current price of the shares.
- Raises a ValueError if `quantity` is less than or equal to zero, or if the user can't afford to buy the shares.

#### `sellShares(self, symbol: str, quantity: int) -> None`
- Function to record the selling of shares.
- Raises a ValueError if `quantity` is less than or equal to zero, or if the user doesn't own the shares being sold.

#### `getPortfolioValue(self) -> float`
- Function to calculate and return the total value of the user's portfolio based on the current share prices.
- Iterates over `holdings` to sum the current value of owned shares.

#### `getProfitLoss(self) -> float`
- Function to calculate the profit or loss based on the total invested amount and the current portfolio value.
- Returns the difference between the current portfolio value and the `initial_deposit`.

#### `getHoldings(self) -> dict`
- Function to return a copy of the `holdings` dictionary, showing the user's shares.

#### `getTransactions(self) -> list`
- Function to return a copy of the `transactions` list, showing all the transactions made by the user.

## Function: get_share_price(symbol: str) -> float

- External function that returns the current price of a share based on the symbol provided.
- For testing purposes, fixed prices will be returned:
  - AAPL: 150.0
  - TSLA: 700.0
  - GOOGL: 2800.0

### Example Implementation:

```python
def get_share_price(symbol: str) -> float:
    prices = {
        'AAPL': 150.0,
        'TSLA': 700.0,
        'GOOGL': 2800.0
    }
    return prices.get(symbol, 0.0)
```

This design outlines the entire functionality and structure needed for a trading simulation account management system, providing a clear definition of classes and methods that can be implemented in the `accounts.py` module.