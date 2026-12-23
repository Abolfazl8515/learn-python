shoppingList1 = ["Milk","Cheese","Butter","Tomato","Banana","Apple"] 
shoppingList2 = ["Orange","Cheese","Kiwi","Tomato","Banana","Butter"] 

def fruitChecker(fruit1,fruit2):
    if(fruit1==fruit2):
        print(fruit1)


res=list(map(fruitChecker,shoppingList1,shoppingList2))