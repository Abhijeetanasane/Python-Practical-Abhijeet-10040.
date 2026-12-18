# Name: Abhijeet | Roll No: 10040 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application
import re

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, holder, balance=0.0):
        if not BankAccount.validate_account_number(acc_no):
            raise ValueError("Account number must be 'AC' followed by 6 digits")
        self._acc_no = acc_no            # protected
        self.holder = holder
        self.__balance = balance         # private
        self.history = []
        BankAccount.total_accounts += 1

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.history.append(f"Deposit +{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:      # overdraft protection
            raise ValueError("Insufficient funds")
        self.__balance -= amount
        self.history.append(f"Withdraw -{amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transfer to {other.acc_no} -{amount:.2f}")
        other.history.append(f"Transfer from {self.acc_no} +{amount:.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(acc_no):
        return bool(re.fullmatch(r"AC\d{6}", acc_no))

    def __str__(self):
        return f"{self._acc_no} | {self.holder} | Balance: {self.__balance:.2f}"

accounts = {}

def pick(prompt):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        raise KeyError("Account not found")
    return acc

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.History "
          "7.Set interest rate 8.Bank info 0.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            no = input("Account no (AC123456): ").strip()
            accounts[no] = BankAccount(no, input("Holder: "), float(input("Opening balance: ")))
        elif ch == "2":
            pick("Account no: ").deposit(float(input("Amount: ")))
        elif ch == "3":
            pick("Account no: ").withdraw(float(input("Amount: ")))
        elif ch == "4":
            src, dst = pick("From account: "), pick("To account: ")
            src.transfer(dst, float(input("Amount: ")))
        elif ch == "5":
            print(pick("Account no: "))
        elif ch == "6":
            print(*pick("Account no: ").history, sep="\n")
        elif ch == "7":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
        elif ch == "8":
            print(f"Accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
        elif ch == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as e:
        print("Error:", e)
