balance = 0
key_documents = {}
def check_balance():
    print(f"Your current balance is {balance}")
    print("==============================")

def withdraw(amount):
    global balance
    if amount <= 0:
        print("You cannot withdraw negative amount")
    elif amount > balance:
        print("Cannot withdraw. Insufficient balance")
    else:
        balance -= amount
    print("==============================")

def deposit(amount):
    global balance
    if amount > 0:
        balance = balance + amount
    else:
        print("Cannot deposit negative amount")
    print("==============================")

def update_kyc(docs):
    global kyc_documents
    kyc_documents.update(docs)

def check_kyc():
    if len(kyc_documents) == 0:
        print("No kyc documents available")
    else:
        for doc in kyc_documents:
             print(f"{doc} : {kyc_documents[doc]}")


if __name__ == "__main__":
    print("==============================")
    print("Welcome to Banking Application")
    print("==============================")

    while True:
        print("1. Check balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Check KYC")
        print("5. Update KYC")
        print("6. Exit")

        choice = (input("Enter your choice: "))
        print("==============================")

        if choice == '1':
            check_balance()

        elif choice == '2':
            amount = int(input("Enter amount to withdraw: "))
            withdraw(amount)
            if balance > amount:
                print(f"The amount {amount} rupees have been withdrawn successfully")
            

        elif choice == '3':
            amount = int(input("Enter amount to deposit: "))
            deposit(amount)
            print(f"The amount {amount} rupees has been deposited successfully")

        elif choice == '4':
            check_kyc()

        elif choice == '5':
            kyc_docs = {}
            n_documents = int(input("Enter documents you want to add: "))
            for i in range(n_documents):
                key = ("Enter the document type")
                value = ("Enter the document no.")
                kyc_docs[key] = value
            update_kyc(kyc_docs)
            print("KYC Updated")

        elif choice == '6':
            print("Quitting have a nice day")
            break

        else:
            print("Invalid choice")

    print("Thank you for using Banking Application")

