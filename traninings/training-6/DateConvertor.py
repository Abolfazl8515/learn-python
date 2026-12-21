import datetime

def dateConvertor(date:str):
    dateList=date.split("/")
    year,month,day = dateList[0],dateList[1],dateList[2]
    convertedYear = int(year)+621
    convertedMonth = int(month)+2
    convertedDay = int(day)+20
    convertedDate = "/".join(
    map(str, [convertedYear, convertedMonth, convertedDay])
    )
    now = datetime.datetime.now()
    targetDate = datetime.datetime(convertedYear,convertedMonth,convertedDay)
    timeDifference = targetDate - now
    yield convertedDate
    yield timeDifference.days


userDate = input("Enter Date (For Example: 1399/06/20):")

converted = dateConvertor(userDate)
convertedDate = next(converted)
differenceDays = next(converted)

print(f"converted date:{convertedDate}")
print(f"difference date:{differenceDays}")