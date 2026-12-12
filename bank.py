import uuid
# first user needs to create a bank account
# for that user name, f name, age, initil amount

class Bank:
    accounts =[]
    

    def __init__(self, user_name, father_name, user_age, initial_amount):
        self.account_id = str(uuid.uuid4())
        self.user_name = user_name
        self.father_name = father_name
        self.user_age = user_age
        self.balance = initial_amount
        self.is_created = False
        self.transactions = []
    def create_account(self):
        if self.is_created:
            print("Account already created")
            return
        if self.user_age > 18 and self.balance >= 1000:
            Bank.accounts.append(self)
            self.is_created = True
            print("Account created")
            print("Account id is :", self.account_id)
            
            
            
            
            
        else:
            print(f"Account cant be create make sure you are above 18 and initial amount must be 1000 or greater")
            return

    def credit_amount(self, amount):
        if not self.is_created:
            print("Account not created yet")
            return
        if amount < = 0:
            print("Print amount must be greater than 0")
            return
        self.transactions.append({"type":"credit", "amount": amount, "balance": self.balance + amount})
        self.balance += amount
        print(f"{amount} was added to your account")
        print("new balnce", self.balance)
        return self.balance
        
        
        

    def debit_amount(self, amount):
        if not self.is_created:
            print("Account not created yet")
            return
        if amount < 0:
            print("you cant withdraw minus")
            return
        if amount > self.balance:
            print("not enough balance")
            return
        

        self.transactions.append({"type":"debit", "amount": amount, "balance": self.balance - amount})
        self.balance -= amount
        print(f"{amount} was removed from your account")
        print("new balnce", self.balance)
        return self.balance

    def show_bal(self):
        if not self.is_created:
            print("Account not created yet")
            return
        print("current bal is : ", self.balance)
        
    def show_account_details(self):
        if not self.is_created:
            print("Account not created yet")
            return
        print("Account id is :", self.account_id)
        print("Account holder name is :", self.user_name)
        print("Account holder father name is :", self.father_name)
        print("Account holder age is :", self.user_age)
        print("Account balance is :", self.balance)
    
    def show_transactions(self):
        if not self.is_created:
            print("Account not created yet")
            return
        if not self.transactions:
            print("no transactions yet")
            return
        for transaction in self.transactions:
            print(transaction)


        
        
        

    


asar = Bank("asar", "aman", 20, 15000)

asar.credit_amount(15000)
asar.debit_amount(10000)

asar.show_transactions()
