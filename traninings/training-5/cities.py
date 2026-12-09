cityList = ["city1","city2","city3","city4","city5","city6"]
populationList = [300000, 1000000, 3800000, 500000, 1900000, 100000]
areaListSquarekilometer = [100, 200, 500, 150, 300, 100] 

def kilometerToHectare(numList:list):
    return [x*100 for x in numList]

def calcPopulationDensity(population:list,areaListSquarekilometer:list):
    areaToHectare = kilometerToHectare(areaListSquarekilometer)

    return [(pop/areaToHectare[indexArea]) for indexArea,pop in enumerate(population)]

def showPopulationDensity():
    populationDensity = calcPopulationDensity(populationList,areaListSquarekilometer)

    return {city:density for city,density in zip(cityList,populationDensity)}

def ShowHighDensities():
    densities = showPopulationDensity()
    return {key:value for key,value in densities.items() if(value>50)}


print("City\tDentisy")

densities = showPopulationDensity()
highDensities = ShowHighDensities()
for key,value in densities.items():
    print(f"{key}\t{value}")
print(100*"-")
print("List of high-Density cities")
for key,value in highDensities.items():
    print(f"{key}\t{value}")