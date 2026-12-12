import uuid
incomes = []
expenses =[]


def add_income():

    try:
        money = int(input("Enter amount: "))
        if money <=0:
           print("Please enter amount greater than 0!")
           return
    except ValueError:
        print("Please enter a valid number!")
        return
    
    
    source = input("Please enter source of the money: ").strip()
    if not source:
        print("Please enter a valid value must be text")
        return

    
        
    
    income ={
        "id":str(uuid.uuid4()),
        "amount": money,
        "type": source,
    }

    incomes.append(income)

    print(incomes)
    






def add_expense():
    amount = int(input("Please enter expense amount: "))
    if amount <=0:
        print("Please enter amount greater than 0")
        return
    source = input("Please enter expense source: ")

    expense_item={
        "id": str(uuid.uuid4()),
        "amount": amount,
        "expense_source": source
    }

    expenses.append(expense_item)
    print("expenses", expenses)




def view(items, label):
    
    for item in items:
        print(label, item["amount"])
        


def view_transcations():
    if len(incomes) >= 1:
        print("*****Incomes*****")
        view(incomes, "Income_Amount")
        
    else:
        print("no income yet")

    if len(expenses) >=1:
        print("*****expenses&&&&&&")
        view(expenses, "Expense_Amount")
       
    else:
        print("no expense found")





def cal_in():
     
    total_income = 0
    
    for income in incomes:
        data = income["amount"]
        total_income +=data
        print(data)
        print("now",total_income)
        return total_income






def total_expn():
    total_expense =0

   

    for expense in expenses:
        data = expense["amount"]
        total_expense += data
        print("expenses", total_expense)
        return total_expense





def cal_bal():
    total_income = cal_in()
    total_expense = total_expn()
    balance = total_income - total_expense 
    print("remaining" , balance)



            
    
        
    


while True:

    print("******Expense tracker****")
    print("1 to add income")
    print("2 to add expense")
    print("3 to view transcations")
    print("4 to calculate income")
    print("5 to cal expenses")
    print("6 to calculate bal")
    print("7 to exit")

    option = input("Choose an option: ")

    if option == "1":
        add_income()
    elif option == "2":
        add_expense()
    elif option == "3":
        view_transcations()
    elif option == "4":
        cal_in()
    elif option == "5":
        total_expn()
    elif option == "6":
        cal_bal()
    elif option == "7":
        break
    else:
        print("Invald option")






