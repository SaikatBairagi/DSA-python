shopping = ["Milk", "Bread", "Eggs", "Butter", "Coffee"]
shopping.remove("Eggs")
print(f"after removing eggs {shopping}")
print(f"Last item in the list {shopping.pop()}")
del shopping[1]
print(f"Shopping lise after removing the 1st item {shopping}")
print(f"If butter present {'Butter' in shopping}")
