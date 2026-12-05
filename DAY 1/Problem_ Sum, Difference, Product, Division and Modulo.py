A, B = map(int, input().split())

print(A + B)
print(A - B)
print(A * B)
if A<0 or B<0 :
  a=abs(A)//abs(B)
  b=abs(A)%abs(B)
  print(a*-1)
  print(b*-1)
else :
  print(A//B)
  print(A % B)