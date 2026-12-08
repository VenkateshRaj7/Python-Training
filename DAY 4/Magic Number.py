n = int(input().strip())

while n > 9:
    s = 0
    for ch in str(n):
        s += int(ch)
    n = s

if n == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")