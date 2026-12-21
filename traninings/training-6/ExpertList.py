from enum import Enum

class Majors(Enum):
    Math = "M"
    Computer = "C"
    IndustrialEngineering = "IE"
    ElectricalEngineering = "EE"


expertList1 = [("Ali","Ahmadi","M",35), ("Sima","Sadri","C",39), 
("Ahmad","Moradi","M",30), ("Ftemeh","Majd","C",29), ("Sara","Biglar","IE",27), 
("Reza","Rahnama","EE",45)] 
expertList2 = [("Mina","Gohari","EE",40), ("Iman","Shams","M",26), 
("Farzad","Yeganeh","M",41), ("Ali","Imani","C",33), ("Aref","Alameh","M",32), 
("Narges","Sohrabi","C",35)] 

experts = expertList1 + expertList2
experts.sort(key=lambda major:major[2])

mathExperts = [item for item in experts if item[2]==Majors.Math.value]
print(mathExperts)
groupSize = 3

mathGroups = [
    mathExperts[i:i + groupSize]
    for i in range(0, len(mathExperts), groupSize)
]

for index,group in enumerate(mathGroups):
    print(f"group {index+1}:")
    for expert in group:
        print(expert)
