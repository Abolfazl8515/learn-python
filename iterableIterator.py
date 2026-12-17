# list1 = [12,34,56,67,6,755]
# list1Iter = iter(list1)
# print(next(list1Iter))
# print(next(list1Iter))
# print(next(list1Iter))

# list1 = [12,34,56,67,6,755]
# print(sum(list1))
# print(min(list1))
# list2 = sorted(list1,reverse=True)
# print(list2)

# list1=[True,False,False,True,True,False]
# list2=[True,True,True,True,True,True]
# list3=[False,False,False,False,False,False]

# print(any(list1))
# print(any(list2))
# print(any(list3))

# print(all(list1))
# print(all(list2))
# print(all(list3))

class FibonacciSequence:
    def __init__(self,prev,current):
        self.current = current
        self.prev = prev
        self.nums = []

    def __iter__(self):
        pass
    def __next__(self):
        if(len(self.nums)<=1):
            self.nums.append(self.prev+self.current)
        else:
            lastItem = self.nums[len(self.nums)-1]
            prevLastItem = self.nums[len(self.nums)-2]
            self.nums.append(lastItem+prevLastItem)


fibonacciSequence = FibonacciSequence(0,1)
for i in range(1,40):
    next(fibonacciSequence)

for i in fibonacciSequence.nums:
    print(i)