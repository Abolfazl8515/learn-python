from mysql.connector import connect

class ConnectDB:
    def __init__(self):
        self.db = None

    def connectDB(self):
        try:
            self.db = connect(host="localhost",user="root",password="ronaldo?@#",database="library")
            cursor = self.db.cursor()
            cursor.execute("CREATE TABLE books (bookCode varchar(64) PRIMARY KEY UNIQUE, bookTitle varchar(64) NOT NULL, author varchar(64) NOT NULL, publisher varchar(64) NOT NULL)")
        except Exception as error:
            print(error)

    