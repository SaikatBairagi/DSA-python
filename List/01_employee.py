from functools import cmp_to_key
from itertools import groupby

employees = [
    {"name": "John", "department": "IT", "salary": 90000},
    {"name": "Sam", "department": "HR", "salary": 70000},
    {"name": "Mike", "department": "IT", "salary": 110000},
]

# Only IT employees List
IT_employees = [emp for emp in employees if emp["department"] == "IT"]
print(IT_employees)

# Using Lambda filter for only HR employee

HR_emp = list(filter(lambda emp: emp["department"] == "HR", employees))
print(f"HR Employee: {HR_emp}")


def sort_by_salary(a, b):
    if a["salary"] > b["salary"]:
        return 1
    elif a["salary"] < b["salary"]:
        return -1
    return 0


# employees.sort(key=cmp_to_key(sort_by_salary))
# print(f"Employee after sorting {employees}")

# Sorting with Lambda

employees.sort(key=lambda emp: emp["salary"])
print(employees)

# group by depertment
# Key take away need to sort before the grouping
employees.sort(key=lambda emp: emp["department"])
print(f"employee after sorting {employees}")
dept_group = {}
for dept, group in groupby(employees, lambda emp: emp["department"]):
    dept_group[dept] = list(group)

print(f"Group by depertment {dept_group}")

# Create a Dict with Emp_name: emp
emp_dict = {emp["name"]: emp for emp in employees}
print(f"Employee Dict {emp_dict}")
