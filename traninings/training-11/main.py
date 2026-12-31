from ui.BookGUI import Book_Gui
from db.DBManager import DBManager

db = DBManager()
books = db.showBooks()

print(books)
Book_Gui(books,"کتابخانه")
