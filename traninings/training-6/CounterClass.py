class Counter:
    def __init__(self,start,end):
        self.start = start
        self.end = end
        self.num = start

    def __iter__(self):
        pass
    def __next__(self):
        self.num+=3

    def count(self):
        print("Output")
        print(50*"-")
        for i in range(self.start,self.end,3):
            next(self)
            print(self.num)


counter = Counter(10,100)
counter.count()