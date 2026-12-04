def showOptions():
    print("1.Add New Expense")
    print("2.Show All Expenses")
    print("3.Search Expenses")
    print("4.Show Total Expenses")
    print("5.Expenses by Category")
    print("6.Delete an Expense")
    print("7.Exit")

def checkType(typeValue,value):
        try:
            convertedValue = typeValue(value)
            return convertedValue
        except ValueError:
            print("Please enter a valid number!")
            return False

def checkCategory(categories,userInput):
    for category in categories:
        if(category==userInput):return userInput
    else:
        print("Please enter a valid Category!")
        return False

