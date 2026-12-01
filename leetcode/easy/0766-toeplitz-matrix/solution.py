class Solution(object):
    def isToeplitzMatrix(self, matrix):
        row  = len(matrix)
        col = len(matrix[0])
        for i in range(row-1):
            for j in range(col-1):
                ans = (matrix[i][j])
                if ans != matrix[i+1][j+1]:
                    return False
        return True