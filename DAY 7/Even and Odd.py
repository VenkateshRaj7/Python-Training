number = int(input())
listt = list(map(int, input().split()))

even = []
odd = []

for i in listt:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

if even:
    print("Even:", *even)
else:
    print("Even: NONE")

if odd:
    print("Odd:", *odd)
else:
    print("Odd: NONE")