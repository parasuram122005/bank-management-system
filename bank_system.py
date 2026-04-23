
import json
import os
from datetime import datetime

DATA_FILE = "accounts.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def create_account(data):
    acc_no = input("Account number: ")
    if acc_no in data:
        print("Account already exists.")
        return
    name = input("Account holder name: ")
    data[acc_no] = {"name": name, "balance": 0, "transactions": []}
    save_data(data)
    print(f"Account created for {name}!")

def deposit(data):
    acc = input("Account number: ")
    if acc not in data:
        print("Account not found.")
        return
    try:
        amount = float(input("Amount to deposit: "))
        data[acc]["balance"] += amount
        data[acc]["transactions"].append({"type": "Deposit", "amount": amount, "date": datetime.now().strftime("%Y-%m-%d %H:%M")})
        save_data(data)
        print(f"Deposited ₹{amount:.2f}. New balance: ₹{data[acc]['balance']:.2f}")
    except ValueError:
        print("Invalid amount.")

def withdraw(data):
    acc = input("Account number: ")
    if acc not in data:
        print("Account not found.")
        return
    try:
        amount = float(input("Amount to withdraw: "))
        if amount > data[acc]["balance"]:
            print("Insufficient balance.")
            return
        data[acc]["balance"] -= amount
        data[acc]["transactions"].append({"type": "Withdrawal", "amount": amount, "date": datetime.now().strftime("%Y-%m-%d %H:%M")})
        save_data(data)
        print(f"Withdrawn ₹{amount:.2f}. New balance: ₹{data[acc]['balance']:.2f}")
    except ValueError:
        print("Invalid amount.")

def view_history(data):
    acc = input("Account number: ")
    if acc not in data:
        print("Account not found.")
        return
    info = data[acc]
    print(f"\n=== Account: {acc} | {info['name']} ===")
    print(f"Balance: ₹{info['balance']:.2f}")
    print("\nTransaction History:")
    print(f"{'Type':<15} {'Amount':>10}  {'Date'}")
    print("-" * 45)
    for t in info["transactions"]:
        print(f"{t['type']:<15} ₹{t['amount']:>9.2f}  {t['date']}")

def main():
    data = load_data()
    while True:
        print("\n=== Bank Management System ===")
        print("1. Create Account\n2. Deposit\n3. Withdraw\n4. Transaction History\n5. Exit")
        ch = input("Choose: ")
        if ch == "1": create_account(data)
        elif ch == "2": deposit(data)
        elif ch == "3": withdraw(data)
        elif ch == "4": view_history(data)
        elif ch == "5": break
        else: print("Invalid option.")

if __name__ == "__main__":
    main()
