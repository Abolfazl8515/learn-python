import math
numberList = [4, 3, 8, 0, -3, -45, 2, 10, -16, 23, 9, 1, -6, 55, 3.4, 6, 11.5] 

def numFormatter(func):
    def inner(list:list):
        formattedList = []
        for i in list:
            if not(i<0 or i%1!=0):
                formattedList.append(i)

        return func(formattedList)
    return inner

@numFormatter
def factorial(list:list):
    for i in list:
        print(math.factorial(i))

factorial(numberList)