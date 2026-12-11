size=int(input())
li=list(map(int,input().split()))
element=int(input())
res=[]
for i in li:
  if (i!=element):
    res.append(i)
print(*res)