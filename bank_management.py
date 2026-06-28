accounts = {}

def add_account(data):
    acc_number = int(input("Enter Account Number: "))
    customer_name = input("Enter Customer Name: ")
    balance = int(input("Enter Balance: "))
    if acc_number in data:
        print("Account already exists.")
    else:
        data[acc_number] = {
            "name": customer_name,
            "balance": balance
        }
        print(f"{acc_number} added successfully ")

def deposit(data):
    acc_num = int(input("Enter your Account number: "))
    if acc_num in data:
        dep_amt = int(input("Enter deposit amout: "))
        if dep_amt <= 0:
            print("Invalid amount.")
        else:
            data[acc_num]["balance"] += dep_amt
            print("Current Balance:", data[acc_num]["balance"] )
    else:
        print(f"Account {acc_num}  not Found")
    


def withdraw(data):
    acc_num = int(input("Enter account Number: "))
    if acc_num in data:
        withdraw_amount = int(input("Enter withdraw amount: "))
        if withdraw_amount <= 0:
            print("Invalid amount.")
        elif data[acc_num]["balance"] >= withdraw_amount:
            data[acc_num]["balance"] -= withdraw_amount
            print("Withdrawal successful")
            print("Remaining Balance:", data[acc_num]["balance"])
        else:
            print("Insufficient Balance")
    else:
        print("Account not Found")
    
    
def check_balance(data):
    acc_number = int(input("Enter account Number: "))
    if acc_number in data:
        print(f"Account Number  : {acc_number}")
        print(f"Customer Name   : {data[acc_number]['name']}")
        print(f"Balance         : {data[acc_number]['balance']}")
    else:
        print("Account Not found")

def update_customer_name(data):
    acc_number = int(input("Enter account Number: "))
    if acc_number in data:
        new_name = input("Enter New name: ")
        data[acc_number].update({
            "name": new_name
        })
        print("Name is updated successfully")
        print(data[acc_number])
    else:
        print("Account not Found")

def delete_account(data):
    acc_number = int(input("Enter account Number: "))
    if acc_number in data:
        del data[acc_number]
        print(f"{acc_number} is deleted successfully")
    else:
        print("Account not found")

def display_all_accounts(data):
    if not data:
        print("No accounts found.")
    else:
        for acc_no, details in data.items():
            print(f"Account Number : {acc_no}")
            print(f"Customer Name  : {details['name']}")
            print(f"Balance        : {details['balance']}")
while True:
    print("======== Bank Menu ========")
    print("1. Add Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Update Customer Name")
    print("6. Delete Account")
    print("7. Display all accounts")
    print("8. Exit")

    choice = int(input("Enter you choice: "))
    if choice == 1: 
        add_account(accounts)
    elif choice == 2:
        deposit(accounts)
    elif choice == 3:
        withdraw(accounts)
    elif choice == 4:
        check_balance(accounts)
    elif choice == 5:
        update_customer_name(accounts)
    elif choice == 6:
        delete_account(accounts)
    elif choice == 7:
        display_all_accounts(accounts)
    elif choice == 8:
        print("Thank you for using Bank Management System.")
        break
    else:
        print("Invalid Choice. Try again.")
