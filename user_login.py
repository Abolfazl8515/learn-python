correctUserName = "Abolfazl"
correctPassword = "123"
maxAttempts = 3
max = 0

while(max<3):
    userNameInput = input("Please enter your user name:")
    userPasswordInput = input("Please enter your password:")
    if(userNameInput==correctUserName and userPasswordInput==correctPassword):
        print("Login successful!")
        break
    else:
        print("Wrong password or username!")
        max+=1    

if(max==3):
    print("account blocked")