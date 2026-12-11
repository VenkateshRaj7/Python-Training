n = int(input())
nums = list(map(int, input().split()))

largest = None
second = None

for x in nums:
  if(largest is None or x > largest):
    second = largest
    largest = x
  elif(x != largest and (second is None or x > second)):
    second = x

if second is None:
  print("NONE")
else:
  print(second)