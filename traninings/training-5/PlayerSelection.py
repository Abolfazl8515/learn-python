class PlayerErrors(Exception):
    def __init__(self,message):
        super().__init__(message)
        self.message = message

    def checkAge(age):
        ageConvert = PlayerErrors.checkInt(age,"Age")
        if(ageConvert<15 or ageConvert>35):
            raise PlayerErrors(f"Age out of range\nThis person is not allowed to register")
        
        return age

    def checkWeight(self,weight):
        weightConvert = PlayerErrors.checkInt(weight,"Weight")
        if(weightConvert<50 or weightConvert>75):
            raise PlayerErrors(f"Weight out of range\nThis person is not allowed to register")
        return weight
        
    def checkHeight(height):
        heightConvert = PlayerErrors.checkFloat(height,"Height")
        if(heightConvert<170 or heightConvert>190):
            raise PlayerErrors(f"Height out of range\nThis person is not allowed to register")
        return height

    @staticmethod
    def checkInt(n,title):
        if(int(n)):
            return int(n)
        else:
            raise PlayerErrors(f"{title} is not valid")
        
    def checkFloat(n,title):
        if(float(n)):
            return float(n)
        else:
            raise PlayerErrors(f"{title} is not valid")

class PlayerSelection:
    def __init__(self,playerCode,age,height,weight):
        self.playerCode = playerCode
        self.age = age
        self.height = height
        self.weight = weight

    def registerPlayer(self):
        try:
            PlayerErrors.checkAge(self.age)
            PlayerErrors.checkWeight(self.weight)
            PlayerErrors.checkHeight(self.height)
            print("Player added successfully!")
            print(50*"-")
            return {"playerCode":self.playerCode,"Age":self.age,"Weight":self.weight,"Height":self.height}
        except PlayerErrors as e:
            print(e)

validPlayers = []
while True:
    print("Please enter player info(exit:0):")
    playerCode = input("Please enter Player code:")
    if(int(playerCode)==0): 
        break
    playerAge = input("Please enter Player Age:")
    playerHeight = input("Please enter Player Height:")
    playerWeight = input("Please enter Player Weight:")
    player = PlayerSelection(playerCode,playerAge,playerHeight,playerWeight)
    registeredPlayer = player.registerPlayer()
    validPlayers.append(registeredPlayer)

for player in validPlayers:
    print(f"code:{player["playerCode"]}\tAge:{player["Age"]}\tWeight:{player["Weight"]}\tHeight:{player["Height"]}")