
class Atm:
    def __init__(self):
        self.pin = None
        self.balance = 0

        self.menu()

    def menu(self):
        while True:
            user_input = input("""
                Hello! How would you like to proceed?

                1. Enter 1 to create PIN
                2. Enter 2 to deposit
                3. Enter 3 to withdraw
                4. Enter 4 to check balance
                5. Enter 5 to exit

                Enter your choice: """)

            if user_input == "1":
                self.create_pin()

            elif user_input == "2":
                self.deposit()

            elif user_input == "3":
                self.withdraw()

            elif user_input == "4":
                self.balance_check()

            elif user_input == "5":
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid option. Please try again.")

    def create_pin(self):
        self.pin = input("Enter your PIN: ")
        print("PIN set successfully!")

    def deposit(self):
        if self.pin is None:
            print("Please create your PIN first.")
            return

        temp = input("Enter your PIN: ")

        if temp == self.pin:
            amount = int(input("Enter the amount: "))

            if amount > 0:
                self.balance = self.balance + amount
                print("Deposited successfully!")
            else:
                print("Enter a valid amount.")

        else:
            print("Invalid PIN!")

    def withdraw(self):
        if self.pin is None:
            print("Please create your PIN first.")
            return

        temp = input("Enter your PIN: ")

        if temp == self.pin:
            amount = int(input("Enter the amount: "))

            if amount > 0:
                if amount <= self.balance:
                    self.balance = self.balance - amount
                    print("Operation successful!")
                else:
                    print("Insufficient funds!")

            else:
                print("Enter a valid amount.")

        else:
            print("Invalid PIN!")

    def balance_check(self):
        if self.pin is None:
            print("Please create your PIN first.")
            return

        temp = input("Enter your PIN: ")

        if temp == self.pin:
            print("Your current balance is:", self.balance)

        else:
            print("Invalid PIN!")


obj = Atm()
