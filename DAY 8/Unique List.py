n = int(input())
li = list(map(int, input().split())) if n > 0 else []

unique = []
for num in li:
    if num not in unique:
        unique.append(num)

print(*unique)                                            