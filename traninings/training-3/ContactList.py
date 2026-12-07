class Person:
    def __init__(self,name,family,age):
        self.name = name
        self.family = family
        self.age = age

class Address:
    def __init__(self,cityName,streetName,houseNumber):
        self.cityName = cityName
        self.streetName = streetName
        self.houseNumber = houseNumber


class PhoneBook:
    def __init__(self,contactList:list):
        self.contactList = contactList

    def addContact(self,contact):
        self.contactList.append(contact)

    def searchContact(self,family):
        for item in self.contactList:
            if(item["family"]==family):
                PhoneBook.showContactInfo(item)
                break
        else:
            print("Unknown contact")

    def showContactList(self):
        for item in self.contactList:
            PhoneBook.showContactInfo(item)
            print(100*"-")

    @staticmethod
    def showContactInfo(contact):
        print(f"Name:{contact["name"]}\nfamily:{contact["family"]}\nAge:{contact["age"]}\ncityName:{contact["cityName"]}\nstreetName:{contact["streetName"]}\nhouseNumber:{contact["houseNumber"]}")


class Contact(Person,Address):
    def __init__(self, name, family, age,cityName,streetName,houseNumber):
        Person.__init__(self,name, family, age)
        Address.__init__(self,cityName,streetName,houseNumber)
        self.contact = {"name":name,"family":family,"age":age,"cityName":cityName,"streetName":streetName,"houseNumber":houseNumber}

    def showContactInfo(self):
        info = self.contact
        print(f"Name:{info["name"]}\nfamily:{info["family"]}\nAge:{info["age"]}cityName:{info["cityName"]}\nstreetName:{info["streetName"]}\nhouseNumber:{info["houseNumber"]}")


abolfazl=Contact("Abolfazl","boorboory",20,"Tehran","Bahonar",65)
reza=Contact("reza","rezaie",20,"Tehran","Bahonar",65)
hamid=Contact("hamid","hamidii",20,"Tehran","Bahonar",65)
ahmad=Contact("ahmad","ahmadi",20,"Tehran","Bahonar",65)
ali=Contact("ali","ghorbani",20,"Tehran","Bahonar",65)
contactList = PhoneBook([])
contactList.addContact(abolfazl.contact)
contactList.addContact(reza.contact)
contactList.addContact(hamid.contact)
contactList.addContact(ahmad.contact)
contactList.addContact(ali.contact)
contactList.showContactList()

print("Search:")
contactList.searchContact("ghorbani")
