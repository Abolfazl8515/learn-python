class Student:
    school = "low"
    def __init__(self,studentCode,name,family,level):
        self.studentCode = studentCode
        self.name = name
        self.family = family
        self.level = level

    def __eq__(self, value):
        if(self.level==value.level):
            print("classmates!")

    def __hash__(self):
        return hash(self.studentCode)

    def __str__(self):
        return f"studentcode:{self.studentCode}\tname:{self.name}\tfamily:{self.family}\tlevel:{self.level}"

    @classmethod
    def changeLevel(cls,level):
        cls.school = level



    @staticmethod
    def showLessons():
        if(Student.school=="low"):
            print("English")
        elif(Student.school=="medium"):
            print("Math")
        else:
            print("Chemist")

std1=Student(1,"Abolfazl","boorboory","low")
std2=Student(2,"Reza","ahmadi","medium")
std3=Student(3,"mahdi","lotfi","high")
std4=Student(4,"mohammad","ghorbani","low")

std1.changeLevel("medium")
std1.showLessons()

students = set()
students.add(std1)
students.add(std2)
students.add(std3)
students.add(std4)

for std in students:
    print(std)