numbers = [56,7,8,9,23,45,7,8,5656,45,23,1342,5546,7864,34,23,6]
n=len(numbers)-1

for i in range(n):
    for j in range(n):
        if(numbers[j]>(numbers[j+1])):
            numbers[j],numbers[j+1] = numbers[j+1],numbers[j]
    

print(numbers)