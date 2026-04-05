d1 = "GCATGCG"
d2 = "GATTACA"
cols = len(d1)
rows = len(d2)
matrix = [[0 for _ in range(cols + 1)] for _ in range(rows + 1)]

for j in range(cols + 1):
    if j == 0:
        matrix[0][j] = 0
    else:
        matrix[0][j] = -(1) * j

for i in range(rows + 1):
    if i == 0:
        matrix[i][0] = 0
    else:
        matrix[i][0] = -(1) * i

for row in matrix:
    print('\t'.join(str(cell) for cell in row))

bi = rows
bj = cols

penality = -1
match = 1
biggest = 0
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        a = 0
        if d2[i - 1] == d1[j - 1]:
            a = matrix[i - 1][j - 1] + match
        else:
            a = matrix[i - 1][j - 1] + penality
        b = matrix[i - 1][j] + penality
        c = matrix[i][j - 1] + penality
        
        matrix[i][j] = max(a, b, c)

        # for l in matrix:
        #     for k in l:
        #         if k > biggest:
        #             biggest = k
        # matrix[i][j] = biggest
        # x = matrix[i - 1][j - 1]
        # y = matrix[i - 1][j]
        # z = matrix[i][j - 1]

for i in range(len(matrix)):
    print(matrix[i])
# print(bi,bj)
# print(matrix[bi][bj])
# print(d2[bi-1],d1[bj-1])
s1 = ""
s2 = ""
# s1 = s1 + d1[bj - 1]
# s2 = s2 + d2[bi - 1]
while bi > 0 or bj > 0:
    if bi > 0 and bj > 0:
        score = match if d1[bj-1] == d2[bi-1] else penality
        if matrix[bi][bj] == matrix[bi-1][bj-1] + score:
            s1 = s1 + d1[bj - 1]
            s2 = s2 + d2[bi - 1]
            bi = bi - 1
            bj = bj - 1
            continue
            
    if bi > 0 and matrix[bi][bj] == matrix[bi-1][bj] + penality:
        s1 = s1 + "-"
        s2 = s2 + d2[bi - 1]
        bi = bi - 1
    elif bj > 0:
        s1 = s1 + d1[bj - 1]
        s2 = s2 + "-"
        bj = bj - 1
    # break
print(" ".join(reversed(s1)))
print(" ".join(reversed(s2)))
