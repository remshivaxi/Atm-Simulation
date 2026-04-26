from account import Account
from transactions import TransactionHistory
from operations import deposit, withdraw, check_balance

def main():
    account = Account(1000)  # initial balance
    history = TransactionHistory()

    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("Balance:", check_balance(account))

        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            print(deposit(account, history, amount))

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            print(withdraw(account, history, amount))

        elif choice == "4":
            print("\nTransaction History:")
            for record in history.get_statement():
                print(record)

        elif choice == "5":
            print("Thank you for using ATM")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()