s = input().strip()

for d in range(9, -1, -1):
    if s.count(str(d)) >= 2:
        print(d)
        break
else:
    print(-1)