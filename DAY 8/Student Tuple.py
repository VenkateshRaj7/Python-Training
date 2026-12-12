name = input().strip()
roll = input().strip()
dept = input().strip()
mark = input().strip()

student = (name, roll, dept, mark)

print(f"Student Name: {student[0]}")
print(f"Roll Number: {student[1]}")
print(f"Department: {student[2]}")
print(f"Mark: {student[3]}")