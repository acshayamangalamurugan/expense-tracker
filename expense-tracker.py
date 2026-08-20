from functools import reduce
print("================ Expense Tracker ================")
expenses=list()
def add_expense(**kwargs):
    expenses.append(kwargs)
def view_expense():
    for exp in expenses:
        print("Amount:",exp["amount"],"\t","Category:",exp["category"],"\t","Description:",exp["descrp"],"\t","Date : ",exp["date"],"\n")
def total_spending():
    print("Total spending : ",reduce(lambda x,y:x+y["amount"],expenses,0))
def filter_by_category(desired_category):
    desired=list(filter(lambda x:x["category"] == desired_category,expenses))
    print("====",desired_category,"====")
    for items in desired:
        print("Amount: ",items["amount"])
        print("Description: ",items["descrp"])
        print("Date: ",items["date"])
def expenses_above_amount(amount):
    higher=list(filter(lambda x:x["amount"]>amount,expenses))
    for items in higher:
            print("Amount: ",items["amount"])
            print("Category: ",items["category"])
            print("Description: ",items["descrp"])
            print("Date: ",items["date"])
    
def expense_tracker():
    print("1. Add Expense","\n",
          "2. View Expenses","\n",
          "3. Total Spending","\n",
          "4. Filter by Category","\n",
          "5. Expenses Above Amount","\n",
          "6. Exit","\n")
    n=int(input("Enter the number of the desired task:"))
    while (n!=6):
        if n==1:
            add_expense(amount=int(input("Amount : ")),category=input("Category : "),descrp=input("Description : "),date=input("Enter date (sample format dd-mm-yyyy) : "))
        elif n==2:
            view_expense()
        elif n==3:
            total_spending()
        elif n==4:
            cat=input("Enter category : ")
            filter_by_category(cat)
        elif n==5:
            amount=int(input("Enter amount : "))
            expenses_above_amount(amount)
        print("\n")
        n=int(input("Enter the number of the desired task:"))
expense_tracker()
    
    
    
