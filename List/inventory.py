inventory = [50, 120, 0, 75, 200, 30, 150, 0, 90]

a = []
for i in inventory:
    if i > 50:
        a.append(i)
print(f"Inventory > 50 {a}")

# list comprehension
a = [i for i in inventory if i > 100]
print(f"Inventory >100 {a}")

a = [i for i in inventory if i == 0]
print(f"List where inventory is 0 {a}")

a = [i * 2 for i in inventory]
print(f"double inventory {a}")

a = [i for i in inventory if i >= 50 and i <= 100]
print(f"inventory between 50 & 100 {a}")
