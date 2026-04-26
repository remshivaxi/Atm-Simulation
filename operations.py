def deposit(account, history, amount):
    account.update_balance(amount)
    history.add_transaction("Deposit", amount, account.get_balance())
    return "Deposit successful"

def withdraw(account, history, amount):
    if amount > account.get_balance():
        return "Insufficient balance"
    
    account.update_balance(-amount)
    history.add_transaction("Withdraw", amount, account.get_balance())
    return "Withdrawal successful"

def check_balance(account):
    return account.get_balance()