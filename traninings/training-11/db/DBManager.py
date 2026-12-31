from db.CreateDB import CreateDB
from db.ConnectDB import ConnectDB
from BookModel import Book

createDatabase = CreateDB()
createDatabase.createDB()

connectDatabase = ConnectDB()
connectDatabase.connectDB()
myCursor = connectDatabase.db.cursor()

class DBManager:
    def __init__(self):
        self.db = connectDatabase.db
        self.myCursor = myCursor

    def submitBook(self,book):
        try:
            val=book.bookCode,book.bookTitle,book.author,book.publisher
            query="Insert INTO books(bookCode,bookTitle,author,publisher) values(%s,%s,%s,%s)"
            self.myCursor.execute(query,val)
            self.db.commit()
            return True
        except Exception as error:
            print(error)
            return error

    def deleteBook(self, bookCode):
        try:
            query = "DELETE FROM books WHERE bookCode = %s"
            self.myCursor.execute(query, (bookCode,))
            self.db.commit()

            return self.myCursor.rowcount

        except Exception as error:
            print(error)
            self.db.rollback()
            return None


    def searchBooks(self, keyword):
        try:
            query = """
                SELECT * FROM books
                WHERE bookCode LIKE %s
                OR bookTitle LIKE %s
                OR author LIKE %s
                OR publisher LIKE %s
            """

            value = f"%{keyword}%"

            self.myCursor.execute(
                query,
                (value, value, value, value)
            )

            rows = self.myCursor.fetchall()

            return [
                Book(row[0], row[1], row[2], row[3])
                for row in rows
            ]

        except Exception as error:
            print(error)
            return None

    def showBooks(self):
        try:
            self.myCursor.execute("SELECT * FROM books")
            books = self.myCursor.fetchall()
            self.db.commit()
            return [
    Book(row[0], row[1], row[2], row[3])
    for row in books
]
        except Exception as error:
            print(error)
            return error
