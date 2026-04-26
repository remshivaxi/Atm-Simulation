class TransactionHistory:
    def __init__(self):
        self.history = []

    def add_transaction(self, transaction_type, amount, balance):
        record = f"{transaction_type}: ₹{amount} | Balance: ₹{balance}"
        self.history.append(record)

    def get_statement(self):
        return self.history