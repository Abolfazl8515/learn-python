def checkInfo(name,family,birth):
    if(birth<=1340):
        print("You can get Vaccine")
    else:
        print("You cannot get Vaccine")


person = ["Abolfazl","Boorboory",1385]

checkInfo(*person)