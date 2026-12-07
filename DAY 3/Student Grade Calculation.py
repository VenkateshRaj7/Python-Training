sub1=int(input())
sub2=int(input())
sub3=int(input())
sub4=int(input())
sub5=int(input())
Total_marks=(sub1+sub2+sub3+sub4+sub5)
Average_marks=(Total_marks)/5
print("Total Marks:",Total_marks)
print(f"Average Marks: {Average_marks:.2f}")

if (Average_marks>=90):
  print("Grade: A")
elif(Average_marks>=80):
  print("Grade: B")
elif(Average_marks>=70):
  print("Grade: C")
elif(Average_marks>=60):
  print("Grade: D")
elif(Average_marks>=50):
  print("Grade: E")
else:
  print("Grade: Fail")
  
