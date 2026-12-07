salary = float(input())
experience = int(input())

if experience > 10:
    bonus_percent = 0.20
elif experience >= 6:
    bonus_percent = 0.15
elif experience >= 3:
    bonus_percent = 0.10
else:
    bonus_percent = 0.05

bonus = salary * bonus_percent
final_salary = salary + bonus

print(f"Bonus: Rs. {bonus:.1f}")
print(f"Final Salary: Rs. {final_salary:.1f}")