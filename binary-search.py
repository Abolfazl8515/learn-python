numbers = [1,2,3,4,5,6,7,8,9,10]
userInput = int(input("Please enter your number to search:"))
left=0
right=len(numbers)-1
res = -1

while(left<=right):
    mid= (left+right)//2
    if(numbers[mid]==userInput):
        res=mid
        break
    elif(numbers[mid]<userInput):
        left=mid+1
    else:
        right=mid-1

if(res!=-1):
    print(f"Your number was found at:{res}!")
else:
    print("Your number does not found in the list!")
