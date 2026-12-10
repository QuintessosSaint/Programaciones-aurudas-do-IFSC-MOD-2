M = [[0 for _ in range(11)] for _ in range(11)]
M[0][0] = "não sabemos (x)"
for j in range(1, 11):
  M[0][j] = j
for i in range(1, 11):
  M[i][0] = i
for i in range(1, 11):
  for j in range(1, 11):
    M[i][j] = M[i][0] * M[0][j]
for L in M:
  for V in L:
    print(str(V).ljust(4), end="")
  print()  