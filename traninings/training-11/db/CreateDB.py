from mysql.connector import connect

class CreateDB:
    def __init__(self):
        pass

    def createDB(self):
        try:
            db =connect(host="localhost",user="root",password="ronaldo?@#")
            cursor = db.cursor()
            cursor.execute("CREATE DATABASE library")
            db.commit()
        except Exception as error:
            print(error)

    