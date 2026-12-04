from functions import checkType
from functions import checkCategory
import random
class Expense:
    def __init__(self,expenses:list,categories:list):
        self.expenses = expenses
        self.categories = categories

    def addNewExpense(self):
        amount = input("Please Enter your Amount:")
        while True:
            checkedValue=checkType(int,amount)
            if(type(checkedValue)!=bool):
                amount = int(amount)
                break
            else:
                amount = input("Please Enter your Amount:")
        self.ShowCategories()
        category = input("Please Enter your Category:")
        while True:
            checkedCategory = checkCategory(self.categories,category)
            if(type(checkedCategory)!=bool):
                break
            else:
                self.ShowCategories()
                category = input("Please Enter your Category:")
        description = input("Please Enter your Description:")
        date = input("Please Enter your Date:")
        id = random.randint(1,1000)
        expense = {"id":id,"amount":amount,"category":category,"description":description,"date":date}
        self.expenses.append(expense)
        print("Expense added!")

    def showAllExpenses(self):
        print("Here are your expenses:")
        for exp in self.expenses:
            print(f"id:{exp["id"]}")
            print(f"Amount:{exp["amount"]}")
            print(f"category:{exp["category"]}")
            print(f"description:{exp["description"]}")
            print(f"date:{exp["date"]}")
            print(100*"-")
    
    def searchExpense(self):
        searches = []
        userSearch = input("Please Enter your expense id or category:")
        checkedValue = checkType(int,userSearch)
        if(type(checkedValue)!=bool):
            for exp in self.expenses:
                if(exp["id"]==checkedValue):
                    searches.append(exp)
        else:
            for exp in self.expenses:
                if(exp["category"]==userSearch):
                    searches.append(exp)

        if(len(searches)!=0):
            for item in searches:
                self.showSingleExpense(item)
        else:
            print(f"There is no expenses based on your search:{userSearch}")
            print(100*"-")

    def showTotalExpenses(self):
        total=0
        for expense in self.expenses:
            total+=expense["amount"]
        print(f"Your total expenses:{total}")

    def expenseByCategory(self):
        for category in self.categories:
            for expense in self.expenses:
                if(expense["category"] == category):
                    print(category+":")
                    self.showSingleExpense(expense)
    def deleteExpense(self):
            self.showAllExpenses()
            userInput = input("Please type your expense id you want to delete:")
            checkedValue = checkType(int,userInput)
            isFound = False
            for expense in self.expenses:
                if(type(checkedValue)!=bool):
                    if(expense["id"]==checkedValue):
                        isFound = True
                        index = self.expenses.index(expense)
                        del self.expenses[index]
                        print("The expense deleted!")
                        break
                else:
                    self.deleteExpense() 

            if(isFound==False):
                print("The id does not found")
            


    def showSingleExpense(self,expense):
        print("Here are your expenses:")
        print(f"id:{expense["id"]}")
        print(f"Amount:{expense["amount"]}")
        print(f"category:{expense["category"]}")
        print(f"description:{expense["description"]}")
        print(f"date:{expense["date"]}")
        print(100*"-")

    def ShowCategories(self):
        print("Available categories: ")
        for category in self.categories:
            print(category)
