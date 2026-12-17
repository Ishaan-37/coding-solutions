class Solution(object):
    def luckyNumbers(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        ans = []
        for i in range(rows):
            for j in range(cols):
                row_min = min(matrix[i])
                col_max = max(matrix[r][j] for r in range(rows))
                if matrix[i][j] == row_min and matrix[i][j] == col_max:
                    ans.append(matrix[i][j])  
        return ans