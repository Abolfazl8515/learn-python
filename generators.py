# def fun1():
#     yield "Abolfazl"
#     yield "boorboory"
#     yield False

# list1 = list(fun1())
# print(any(list1))
# print(all(list1))
# print(list1)
 
list1 = (x for x in range(1,100))
list2 = list(list1)
print(list2)