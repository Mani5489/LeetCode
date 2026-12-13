class Solution:
    def checkValid(self, matrix: list[list[int]]) -> bool:
        r, c = [], []
        k = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                r.append(matrix[i][j])
            c.append([x[k] for x in matrix])
            k += 1
        # print(r, c)
        rd = all(len(set(row)) == len(matrix) for row in matrix)
        cd = all(len(set(col)) == len(matrix) for col in c)
        return rd and cd