from functools import reduce
print("================ Expense Tracker ================")
expenses=list()
def add_expense(amount,category,descrp,date):
    expenses.append([amount,category,descrp,date])
def view_expense():
    for exp in expenses:
        print("Amount:",exp[0],"\t","Category:",exp[1],"\t","Description:",exp[2],"\t","Date : ",exp[3],"\n")
def total_spending():
    print("Total spending : ",reduce(lambda x,y:x+y[0],expenses,0))
def filter_by_category(desired_category):
    desired=list(filter(lambda x:x[1] == desired_category,expenses))
    print(desired)
def expenses_above_amount(amount):
    higher=list(filter(lambda x:x[0]>amount,expenses))
    print(higher)
    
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
            amount=int(input("Amount : "))
            category=input("Category : ")
            descrp=input("Description : ")
            date=input("Enter date (sample format dd-mm-yyyy) : ")
            add_expense(amount,category,descrp,date)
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
    
    
    
