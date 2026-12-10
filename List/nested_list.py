students = [
    ["John", 78, 82, 91],
    ["Emma", 95, 88, 92],
    ["David", 67, 74, 70],
    ["Sophia", 89, 94, 90],
]

print(f"Printing Emma {students[1]}")
print(f"Printing Emma's second score {students[1][2]}")
print(f"Printing Sophia's second score {students[-1][1:]}")
john_numbers = students[0][1:]
print(f"Printing John's average score {sum(john_numbers) / len(john_numbers)}")

students_name = [name[0] for name in students]
print(f"Students name {students_name}")

student_gt_80 = [student for student in students if student[1] > 80]
print(f"Prnting stodent name who got >80 in the first subject {student_gt_80}")
