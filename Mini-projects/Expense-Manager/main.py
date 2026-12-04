from ShowMenu import ShowMenu
from ExpenseManager import Expense
from functions import showOptions

def main():
    expenses = [{"id":345,"amount":234,"category":"Food","description":"d","date":"23"}]
    categories = ["Food","Transport","Shopping","Entertainment","Health","Education","Other"]
    showOptions()
    userInput = int(input("Please select an option:"))
    menu = ShowMenu(userInput)
    expenseManager = Expense(expenses,categories)
    while(menu.userInput != 7):
        if(menu.userInput == 1):
            expenseManager.addNewExpense()
        elif(menu.userInput == 2):
            expenseManager.showAllExpenses()
        elif(menu.userInput == 3):
            expenseManager.searchExpense()
        elif(menu.userInput == 4):
            expenseManager.showTotalExpenses()
        elif(menu.userInput == 5):
            expenseManager.expenseByCategory()
        elif(menu.userInput == 6):
            expenseManager.deleteExpense()
        menu.showMenu()
    else:
        print("You exited the program!")


if __name__ == "__main__":
    main()
