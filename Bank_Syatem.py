class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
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
    def __init__(self, name, balance):
        super().__init__(name, balance)
    def withdraw(self,amount):
        min_balance=5000
        current_balance=self.check_balance()
        if current_balance-amount>=min_balance:
            return super().withdraw(amount)
        else:
            return "Minimum Balance Required is 5000 In Savings Account"
class CurrentAccount(BankAccount):
    def __init__(self, name, balance):
        super().__init__(name, balance)
    def withdraw(self,amount):
        if(amount >=10000):
            amount+=100
        return super().withdraw(amount)

print("--- Savings Account ---")
h1=SavingsAccount("Ayyappa",200000)
amount=91
result=h1.withdraw(amount)
if isinstance(result,int):
    print(f"Withdraw {amount} ->remaining: {result}")
else:
    print(f"withdraw {amount} -> {result}")
h1.deposit(300091)
print("balance is:",h1.check_balance())

print("--- Current Account ---")
h2=CurrentAccount("Ayyappa",10050)
amount=1000
result=h2.withdraw(amount)
if isinstance(result,int):
    print(f"Withdraw {amount} ->remaining: {result}")
else:
    print(f"Withdraw  {amount} -> {result}")
h2.deposit(490950)
print("balance is:",h2.check_balance())

