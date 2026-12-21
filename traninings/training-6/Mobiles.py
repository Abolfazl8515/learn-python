class Mobile:
    def __init__(self,brand,model,price,colors:list):
        self.brand = brand
        self.model = model
        self.price = price
        self.colors = colors

    def __str__(self):
        info = {"Brand":self.brand,"Model":self.model,"Price":self.price,"Colors":self.colors}
        return str(info)


mobiles = [
    Mobile("Apple", "iPhone 15", 750, ["Black", "Blue", "Pink"]),
    Mobile("Samsung", "Galaxy S24", 820, ["Black", "Gray", "Violet"]),
    Mobile("Xiaomi", "Redmi Note 13", 280, ["Black", "Blue", "Green"]),
    Mobile("Google", "Pixel 8", 650, ["Hazel", "Black", "Rose"]),
    Mobile("OnePlus", "12R", 550, ["Blue", "Gray"]),
    Mobile("Nokia", "G42", 220, ["Gray", "Purple"]),
    Mobile("Motorola", "Edge 40", 400, ["Black", "Green", "Blue"]),
    Mobile("Sony", "Xperia 5 V", 700, ["Black", "Blue"]),
    Mobile("Huawei", "P60 Pro", 680, ["Black", "White", "Green"]),
    Mobile("Asus", "ROG Phone 8", 950, ["Black", "Gray"])
]

for mobile in mobiles:
    print(mobile)