"""
employees = ["John", "Emma", "David", "Sophia"]


Perform these operations:
1. Add "Michael" to the end.
2. Add "Robert" and "Olivia" using a single list operation.
3. Insert "James" at index 2.
4. Print the first employee.
5. Print the last employee.
6. Print the number of employees.
"""

employees = ["John", "Emma", "David", "Sophia"]

# 1 List.append(Obj) appends at the end of the List

employees.append("Saikat")
print(employees)

# 2 List.extend(iterable) takes an iterable and appends it in the last

emp = ["Rohit", "Manoj"]
employees.extend(emp)
print(employees)

#
# 3 Insert James at index 2
# List.insert(pos, obj) will add the items
# List[pos] = obj will replace the object
#
employees.insert(2, "James")
print(employees)

employees[2] = "emma"
print(employees)

print(
    f"First employee: {employees[0]} Last Employee {employees[-1]} & length {len(employees)}"
)
