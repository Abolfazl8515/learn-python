import json
# str = '{"id":1,"name":"Abolfazl","age":23}'

# print(str)

# obj1=json.loads(str)
# print(obj1["name"])

person1 = {"id":1,"name":"Abolfazl","age":23}

# js=json.dumps(person1)
# print(js)

# with open("jsonFile.json","w") as jsonFile:
#     jsonFile.write(js) 

person1 = {"id":1,"name":"Abolfazl","age":23}
with open("jsonFile.json","w") as jsonFile:
    json.dump(person1,jsonFile,indent=4)