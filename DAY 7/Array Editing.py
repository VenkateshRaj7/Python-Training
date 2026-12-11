size=int(input())
listt=list(map(int,input().split()))
op=list(input().split())
if op[0]=="D":
  index=int(op[1])
  listt.pop(index)
elif(op[0]=='U'):
  index=int(op[1])
  val=int(op[2])
  listt[index]=val
  
if (len(listt)==0):
  print("EMPTY")
else:
  print(*listt)
