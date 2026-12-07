productPriceList1 = [5000,10000,15000,6000,25000,12000,14000,10000,7000,20000] 
productPriceList2 = [4000,12000,16000,5000,22000,10000,16000,11000,5000,18000]

class ProductPrice:
    disCount = .3 
    def __init__(self,productPriceList:list):
        self.productPriceList = productPriceList

    def __add__(self, other):
        for itemIndex, item in enumerate(self.productPriceList):
            avg = (item + other.productPriceList[itemIndex])/2
            print(f"Product{itemIndex+1} Average:{avg}")

    def __mul__(self, other):
        for itemIndex, item in enumerate(self.productPriceList):
            finalStore1 = item * ProductPrice.disCount
            finalStore2 = other.productPriceList[itemIndex] * ProductPrice.disCount
            print(f"Product{itemIndex+1} in store 1 Average:{finalStore1}")
            print(f"Product{itemIndex+1} in store 2 Average:{finalStore2}")
            self.productPriceList[itemIndex] = finalStore1
            other.productPriceList[itemIndex] = finalStore2

    def __truediv__(self, other):
        store1=0
        store2=0
        for itemIndex, item in enumerate(self.productPriceList):
            if(item>other.productPriceList[itemIndex]):
                store2+=1
            else:
                store1+=1

        print(f"Number of low-priced items in store1:{store1}")
        print(f"Number of low-priced items in store2:{store2}")

        if(store1>store2):
            print("store 1 is the winner!")
        else:
            print("store 2 is the winner!")

store1 = ProductPrice(productPriceList1)
store2 = ProductPrice(productPriceList2)

store1+store2
print(100*"-")
store1*store2
print(100*"-")
store1/store2