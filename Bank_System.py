import hashlib
def get_int_input(message):
    while True:
        try:
            value=int(input(message))
            return value
        except:
            print("Invalid Input.Enter a number: ")
def get_positive_value(message):
    while True:
        amount=get_int_input(message)
        if amount>0:
            return amount
        else:
            print("Amount must be greater than 0")
def get_valid_pin(message):
    while True:
        pin=input(message)
        if pin.isdigit() and len(pin)==4:
            return pin
        else:
            print("Invalid Enter 4 Digits Only")
def verify_pin(account):
    attempts=3
    while attempts>0:
        pin=input("Enter Your PIN: ")
        if account.validate_pin(pin):
            return True
        else:
            attempts-=1
            print(f"Wrong PIN. Attempts left: {attempts}")
    return False
def get_account_type(message):
    while True:
        acc_type = input(message).strip().lower()
        if acc_type in ["savings", "current"]:
            return acc_type
        else:
            print("Invalid Type Enter-->(Savings or Current)")
def get_account(accounts):
    while True:
        acc_no = get_int_input("Enter Account Number: ")
        if acc_no in accounts:
            return acc_no
        else:
            print("Account Not Found")
class BankAccount:
    def __init__(self,name,balance,pin):
        self.name=name
        self.__balance=balance
        self.__pin_hash = self.__hash_pin(pin)
    def __hash_pin(self,pin):
        return hashlib.sha256(pin.encode()).hexdigest()
    def validate_pin(self,pin):
        return self.__pin_hash==self.__hash_pin(str(pin))
    def deposit(self,amount):
        self.__balance+=amount
        return self.__balance
    def withdraw(self,amount):
        if(amount<=self.__balance):
            self.__balance-=amount
            return self.__balance
        else:
            return "Insufficient Balance"
    def check_balance(self):
        return self.__balance
   
class SavingsAccount(BankAccount):
    def __init__(self, name, balance,pin):
        super().__init__(name, balance,pin)
    def withdraw(self,amount):
        min_balance=5000
        current_balance=self.check_balance()
        if current_balance-amount>=min_balance:
            return super().withdraw(amount)
        else:
            return "Minimum Balance Required is 5000 In Savings Account"
class CurrentAccount(BankAccount):
    def __init__(self, name, balance,pin):
        super().__init__(name, balance,pin)
    def withdraw(self,amount):
        if(amount >=10000):
            amount+=100
        return super().withdraw(amount)

accounts={}
S_Account_no=10001
C_Account_no=20001
while True:
    print("\n1.Account_Creation\n2.Deposit\n3.Withdraw\n4.Check_Balance\n5.Exit")
    ch=get_int_input("Enter Your Choice: ")
    if(ch==1):
        print("-----Welcome Account Creation-----")
        name=input("Enter Your Name: ")
        acc_type=get_account_type("Type Savings/Current: ")
        balance=get_positive_value("Initial Balance: ")
        pin=get_valid_pin("Enter Only 4 Digit Pin:")    
        print("Pin Created")                
        if(acc_type=="savings"):
            attempts=3
            while attempts>0:
                if balance<5000:
                    attempts-=1
                    print(f"Initial Deposit Must Be 5000 -->(Attempts left: {attempts})")
                    if attempts==0:
                        print(f"Creation Failed Due To Invalid Balance")
                        break
                    balance=get_positive_value("Enter Initial Balance Again: ")
                else:
                    accounts[S_Account_no]=SavingsAccount(name,balance,pin)
                    print(f"Your Account Number: {S_Account_no}")
                    S_Account_no+=1
                    break
        elif(acc_type=="current"):
            accounts[C_Account_no]=CurrentAccount(name,balance,pin)
            print(f"Your Account Number: {C_Account_no}")
            C_Account_no+=1
        else:
            print("Invalid Account Type")
    elif ch==2:
        print("-----Deposit-----")
        acc_no=get_account(accounts)
        account = accounts[acc_no]
        if verify_pin(account):
            amount = get_positive_value("Enter Amount To Deposit: ")
            print(f"Balance: {account.deposit(amount)}")
        else:
            print("Authentication Failed")
    elif ch==3:
        print("-----Withdraw-----")
        acc_no=get_account(accounts)
        account=accounts[acc_no]
        if verify_pin(account):
            amount=get_positive_value("Enter Amount To Withdraw: ")
            result=account.withdraw(amount)
            if isinstance(result, str):
                print(result)
            else:
                print(f"Withdraw Successful -> Remaining Balance: {result}")
        else:
            print("Authentication Failed")
    elif ch==4:
        print("-----Check_Balance-----")
        acc_no=get_account(accounts)
        account=accounts[acc_no]
        if verify_pin(account):
            print(f"Account Number: {acc_no} Has {account.check_balance()}")
        else:
            print("Authentication Failed")
    elif ch==5:
        print("Logout Successfully...")
        break
    else:
        print("Invalid Choice")
