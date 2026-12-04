from functions import showOptions
class ShowMenu:
    def __init__(self,userInput):
        self.userInput = userInput


    def showMenu(self):
        showOptions()
        self.userInput = int(input("Please select an option:"))
