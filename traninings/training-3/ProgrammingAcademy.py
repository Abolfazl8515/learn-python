class ProgrammingCourse:
    def __init__(self,courseId,courseStartDate,courseEndDate,courseLevel,courseCost,courseTeacher,courseDays=None):
        self._courseId = courseId
        self._courseStartDate = courseStartDate
        self._courseEndDate = courseEndDate
        self._courseLevel = courseLevel
        self._courseCost = courseCost
        self._courseTeacher = courseTeacher
        self._courseDays = courseDays.copy() if courseDays is not None else []

    def __str__(self):
        return f"courseId:{self._courseId}\ncourseStartDate:{self._courseStartDate}\ncourseEndDate:{self._courseEndDate}\ncourseLevel:{self._courseLevel}\ncourseCost:{self._courseCost}\ncourseTeacher:{self._courseTeacher}\nDays:{",".join(self._courseDays)}"

    def addDay(self,day):
        self._courseDays.append(day)

class Python(ProgrammingCourse):
    def __init__(self, courseId, courseStartDate, courseEndDate, courseLevel, courseCost, courseTeacher, courseDays=None):
        super().__init__(courseId, courseStartDate, courseEndDate, courseLevel, courseCost, courseTeacher, courseDays)

class Java(ProgrammingCourse):
    def __init__(self, courseId, courseStartDate, courseEndDate, courseLevel, courseCost, courseTeacher, courseDays=None):
        super().__init__(courseId, courseStartDate, courseEndDate, courseLevel, courseCost, courseTeacher, courseDays)

class PHP(ProgrammingCourse):
    def __init__(self, courseId, courseStartDate, courseEndDate, courseLevel, courseCost, courseTeacher, courseDays=None):
        super().__init__(courseId, courseStartDate, courseEndDate, courseLevel, courseCost, courseTeacher, courseDays)


pythonBasic = Python(1,"2025-5-6","2025-8-9","Basic",1000000,"Abolfazl boorboory")
pythonBasic.addDay("Sundays")
pythonBasic.addDay("Mondays")
pythonAdvanced = Python(2,"2025-5-8","2025-9-2","Advanced",2000000,"Abolfazl boorboory")
pythonAdvanced.addDay("Fridays")
pythonAdvanced.addDay("Saturdays")
javaBasic = Java(3,"2026-4-6","2026-9-9","Basic",3000000,"Abolfazl boorboory")
javaBasic.addDay("Tuesdays")
javaBasic.addDay("Wednesdays")
javaAdvanced = Java(4,"2026-4-6","2026-9-23","Advanced",4000000,"Abolfazl boorboory")
javaAdvanced.addDay("Sundays")
javaAdvanced.addDay("Mondays")
phpBasic = PHP(5,"2026-7-6","2026-12-9","Basic",5000000,"Abolfazl boorboory")
phpBasic.addDay("Thursdays")
phpBasic.addDay("Mondays")
phpAdvanced = PHP(6,"2026-7-6","2026-11-9","Advanced",6000000,"Abolfazl boorboory")
phpAdvanced.addDay("Sundays")
phpAdvanced.addDay("Mondays")
courses = [pythonBasic,pythonAdvanced,javaBasic,javaAdvanced,phpBasic,phpAdvanced]

for item in courses:
    print(item)
    print(100*"-")