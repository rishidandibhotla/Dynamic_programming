d1 = "TGTTACGG"
d2 = "GGTTGACTA"
cols = len(d1)
rows = len(d2)
matrix = [[0 for _ in range(cols + 1)] for _ in range(rows + 1)]

bi = 0
bj = 0

penality = 2
match = 3
biggest = 0
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        a = 0
        if d2[i - 1] == d1[j - 1]:
            a = matrix[i - 1][j - 1] + match
        else:
            a = matrix[i - 1][j - 1] - match
        b = matrix[i - 1][j] - penality
        c = matrix[i][j - 1] - penality
        greatest = 0
        if a >= b and a >= c and a > 0:
            greatest = a
        elif b >= a and b >= c and b > 0:
            greatest = b
        elif c >= a and c >= b and c > 0:
            greatest = c
        else:
            greatest = 0
        matrix[i][j] = greatest
        if matrix[i][j] >= matrix[bi][bj]:
            bi = i
            bj = j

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
while matrix[bi][bj] > 0:
    x = matrix[bi - 1][bj - 1]
    y = matrix[bi - 1][bj]
    z = matrix[bi][bj - 1]
    # print (x,y,z)
    # print (d1[bj - 2], d2[bi -2])
    if x >= y and x >= z:
        s1 = s1 + d1[bj - 1]
        s2 = s2 + d2[bi - 1]
        bi = bi - 1
        bj = bj - 1
    elif y >= z and y >= x:
        s1 = s1 + "-"
        s2 = s2 + d2[bi - 1]
        bi = bi - 1
    elif z >= x and z >= y:
        s1 = s1 + d1[bj - 1]
        s2 = s2 + "-"
        bj = bj - 1
    # break
print(" ".join(reversed(s1)))
print(" ".join(reversed(s2)))
