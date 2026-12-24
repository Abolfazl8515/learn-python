import json

class FoodMenu:
    def __init__(self,foodCode,foodName,foodPrice,materials:list):
        self.foodCode = foodCode
        self.foodName = foodName
        self.foodPrice = foodPrice
        self.materials = materials

foods = [
    FoodMenu(101, "Pizza", 250000, ["Cheese", "Mushroom", "Tomato", "Dough"]),
    FoodMenu(102, "Hamburger", 180000, ["Beef", "Lettuce", "Tomato", "Bread"]),
    FoodMenu(103, "Pasta", 150000, ["Pasta", "Cream", "Mushroom", "Garlic"]),
    FoodMenu(104, "Fried Chicken", 220000, ["Chicken", "Flour", "Egg", "Spices"]),
    FoodMenu(105, "Caesar Salad", 120000, ["Lettuce", "Chicken", "Cheese", "Sauce"]),
    FoodMenu(106, "Lasagna", 280000, ["Pasta", "Beef", "Cheese", "Tomato"]),
    FoodMenu(107, "Hot Dog", 90000, ["Sausage", "Bread", "Mustard", "Ketchup"]),
    FoodMenu(108, "Steak", 450000, ["Beef", "Butter", "Garlic", "Rosemary"]),
    FoodMenu(109, "Sandwich", 110000, ["Bread", "Chicken", "Cheese", "Lettuce"]),
    FoodMenu(110, "Sushi", 350000, ["Rice", "Salmon", "Seaweed", "Vinegar"])
]

with open("foodMenu.json", "w") as foodMenu:
    json.dump(
        [food.__dict__ for food in foods],
        foodMenu,
        indent=4
    )


