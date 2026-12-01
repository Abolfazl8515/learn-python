numbers = [23,4232,545,468,56,7,6,78,78,89,45,3,43,423]
userInput = int(input("Please enter your number to search:"))
res = -1

for i in range(len(numbers)):
    if(numbers[i]==userInput):
        res=i
        break
if(res != -1):
    print(f"Your number was found at:{res}!")
else:
    print("Your number does not found in the list!")
