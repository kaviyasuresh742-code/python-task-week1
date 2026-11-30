class bankaccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount

            print("amount deposited successfully ")
        else:
            print("invalid deposit amount")

    def withdraw(self,amount):
        if amount<=0:
                    print("invalid deposit amount ")
        elif amount>self.balance:
                print("insufficient balance")
        else:
                self.balance-=amount
                print("amount withdrawn successfully")
        


    def checkbalance(self):
        print("current_balance:",self.balance)

total=int(input("enter the total number of account holders to  deposit and withdraw amount"))
account_holders=[]  
for count in range(total):
            
     name=input("enter your name")
     amount=int(input("enter the total amount in your account"))
     deposit=int(input("enter the amount you are about to deposit"))
     withdraw=int(input("enter the amount to withdraw"))

     account=bankaccount(name,amount)
     account.deposit(deposit)
     account.withdraw(withdraw)
     account.checkbalance()
     account_holders.append(account)
for holders in account_holders:
      print("account_holder:",holders.account_holder)
      holders.checkbalance()