import gradio as gr
from accounts import Account, get_share_price

account = None

def create_account(username, initial_deposit):
    global account
    account = Account(username, float(initial_deposit))
    return f"Account created for {username} with initial deposit of ${initial_deposit}."

def deposit_funds(amount):
    global account
    account.deposit(float(amount))
    return f"Deposited ${amount}. New balance is ${account.balance}."

def withdraw_funds(amount):
    global account
    try:
        account.withdraw(float(amount))
        return f"Withdrew ${amount}. New balance is ${account.balance}."
    except ValueError as e:
        return str(e)

def buy_shares(symbol, quantity):
    global account
    try:
        account.buyShares(symbol, int(quantity))
        return f"Bought {quantity} shares of {symbol}. New balance is ${account.balance}."
    except ValueError as e:
        return str(e)

def sell_shares(symbol, quantity):
    global account
    try:
        account.sellShares(symbol, int(quantity))
        return f"Sold {quantity} shares of {symbol}. New balance is ${account.balance}."
    except ValueError as e:
        return str(e)

def view_portfolio():
    global account
    holdings = account.getHoldings()
    portfolio_value = account.getPortfolioValue()
    return f"Holdings: {holdings}, Portfolio Value: ${portfolio_value:.2f}"

def view_profit_loss():
    global account
    profit_loss = account.getProfitLoss()
    return f"Profit/Loss: ${profit_loss:.2f}"

def view_transactions():
    global account
    transactions = account.getTransactions()
    return f"Transactions: {transactions}"

with gr.Blocks() as app:

    gr.Markdown("# 📈 Trading App")

    state = gr.State(None)  # 🔥 replaces global account
    output = gr.Textbox(label="Output")

    with gr.Tab("Account"):
        username = gr.Textbox(label="Username")
        deposit = gr.Number(label="Initial Deposit")
        btn_create = gr.Button("Create Account")

        btn_create.click(create_account, [username, deposit], [state, output])

    with gr.Tab("Funds"):
        amount = gr.Number(label="Amount")
        btn_deposit = gr.Button("Deposit")
        btn_withdraw = gr.Button("Withdraw")

        btn_deposit.click(deposit_funds, [state, amount], [state, output])
        btn_withdraw.click(withdraw_funds, [state, amount], [state, output])

    with gr.Tab("Trading"):
        symbol = gr.Textbox(label="Symbol")
        qty = gr.Number(label="Quantity")

        btn_buy = gr.Button("Buy")
        btn_sell = gr.Button("Sell")

        btn_buy.click(buy_shares, [state, symbol, qty], [state, output])
        btn_sell.click(sell_shares, [state, symbol, qty], [state, output])

    with gr.Tab("Portfolio"):
        btn_portfolio = gr.Button("View Portfolio")
        btn_pnl = gr.Button("View P/L")
        btn_tx = gr.Button("View Transactions")

        btn_portfolio.click(view_portfolio, state, output)
        btn_pnl.click(view_profit_loss, state, output)
        btn_tx.click(view_transactions, state, output)

app.launch()