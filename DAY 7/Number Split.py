number = int(input())
li = list(map(int, input().split()))[:number]

pos = []
neg = []

for i in li:
    if i > 0:
        pos.append(i)
    elif i < 0:
        neg.append(i)
    else:
      print('')

print(*pos)
print(*neg)