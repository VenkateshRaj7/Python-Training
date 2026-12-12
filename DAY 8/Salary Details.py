emp_id = input().strip()
name = input().strip()
basic_salary = int(input().strip())
bonus = int(input().strip())

employee = (emp_id, name, basic_salary, bonus)
total_salary = employee[2] + employee[3]

print(f"Employee ID: {employee[0]}")
print(f"Employee Name: {employee[1]}")
print(f"Basic Salary: {employee[2]}")
print(f"Bonus: {employee[3]}")
print(f"Total Salary: {total_salary}")