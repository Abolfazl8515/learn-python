import json
femaleEmployee = []
maleMapnaEmployee = []
iranKhoddroEmployee = []
topThreeSalary = []

with open("employee.json","r") as employee:
    jsonEmployee = json.load(employee)
    femaleEmployee = list(filter(lambda em:em["gender"]=="female",jsonEmployee))
    maleMapnaEmployee = list(filter(lambda em:em["gender"]=="male" and em["company"]=="MAPNA",jsonEmployee))
    iranKhoddroEmployee = list(filter(lambda em:em["company"]=="Iran Khodro Co.",jsonEmployee))

    maleEmployee = list(filter(lambda em:em["gender"]=="male",jsonEmployee))
    maleEmployee.sort(key=lambda em:em["salary"],reverse=True)
    topThreeSalary = maleEmployee[0:3].copy()

    print(femaleEmployee)
    print(20*"-")
    print(maleMapnaEmployee)
    print(20*"-")
    print(iranKhoddroEmployee)
    print(20*"-")
    print(topThreeSalary)
