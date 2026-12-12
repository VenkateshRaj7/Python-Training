list_2D = []
for _ in range(3):
  row = list(map(int, input().split()))
  list_2D.append(row)

for i in range(0,3):
  for j in range(i + 1, 3):
    list_2D[i][j], list_2D[j][i] = list_2D[j][i], list_2D[i][j]

for row in list_2D:
  print(*row)
