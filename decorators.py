# def fun1(name):
#     return "Hello "+ name

# print(fun1("Abolfazl"))

# fun2 = fun1
# del fun1
# print(fun2("Reza"))

#Nested functions
# def fun(name):
#     print("inside in fun")
#     def fun2():
#         return "inside in fun2"
#     def fun3():
#         return "inside in fun3"
#     print(fun2())
#     print(fun3())

# fun("Abolfazl")


# def fun1(txt):
#     return "Hello "+txt

# def mainFun(func):
#     print(func("Abolfazl"))

# mainFun(fun1)

# CallBack functions
# def fun1(txt):
#     return "Hello "+txt

# def mainFun(func):
#     return func

# fun = mainFun(fun1("Abolfazl"))
# print(fun)

# def mainFun(fun,name):
#     def fun1():
#         print(60*"-")
#         fun(name)
#         print(60*"*")

#     return fun1

# def printName(name):
#     print(name)


# name = mainFun(printName,"Abolfazl")

# name()

userName = input("Please enter your name:")

def mainFun(fun):
    def fun1(name):
        print(60*"-")
        fun(name)
        print(60*"*")

    return fun1

@mainFun
def printName(name):
    print("Hello "+name)


printName(userName)
