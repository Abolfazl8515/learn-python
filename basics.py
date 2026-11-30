import random
userPoint=0
pcPoint=0

while(userPoint<3 and pcPoint<3):
    print("Please select your choice: 1.Rock 2.Paper 3.Scissors")
    pcChoice = random.randint(1,3);
    userInput = input();
    numUser = float(userInput);
    if(numUser==pcChoice):
        print("Equal")
    elif (numUser==1 and pcChoice==2):
        pcPoint+=1
        print("pc won!")
    elif (numUser==2 and pcChoice==1):
        userPoint+=1
        print("user won!")
    elif (numUser==2 and pcChoice==3):
        pcPoint+=1
        print("pc won!")
    elif (numUser==3 and pcChoice==2):
        userPoint+=1
        print("user won!")
    elif (numUser==1 and pcChoice==3):
        userPoint+=1
        print("user won!")
    elif (numUser==3 and pcChoice==1):
        pcPoint+=1
        print("pc won!")

if(pcPoint==3):
    print("PC is the winner!")
    print("PC:",pcPoint)
    print("USER:",userPoint)
else:
    print("USER is the winner!")
    print("PC:",pcPoint)
    print("USER:",userPoint)
