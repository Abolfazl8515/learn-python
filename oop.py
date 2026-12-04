class Students:
    count=0
    def __init__(self,name,age:int,stdId):
        self.name = name
        self.age = age
        self.stdId = stdId
        Students.count+=1

    def printInfo(self):
        print(self.name)
        print(self.age)
        print(self.stdId)

    def __str__(self):
        return f"{self.name} {self.age} {self.stdId}"

    def __eq__(self, value):
        return self.age == value.age

    @classmethod
    def showCount(cls):
        print(cls.count)

    @staticmethod
    def isValidName(name):
        return len(name)>=3

userName1 = input("name student1:")
userName2 = input("name student2:")

if(Students.isValidName(userName1) and Students.isValidName(userName2)):
    student1 = Students(userName1,23,"48091643212")
    student2 = Students(userName2,45,"04391745214")

student1.printInfo()
Students.showCount()
print(student1.__str__())
print(student2.__eq__(student1))