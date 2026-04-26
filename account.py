class Account:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance

    def get_balance(self):
        return self.balance

    def update_balance(self, amount):
        self.balance += amount