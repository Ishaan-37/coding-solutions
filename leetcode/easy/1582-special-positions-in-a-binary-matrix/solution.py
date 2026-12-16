class Solution(object):
    def numSpecial(self, mat):
        rows = len(mat)        
        cols = len(mat[0])   
        row_sum = [0]* rows
        cols_sum = [0]* cols
        for i in range(rows):
            for j in range(cols):
                row_sum[i] += mat[i][j]
                cols_sum[j] += mat[i][j]
        ans = 0
        for i in range(rows):
            for j in range(cols):
                if mat[i][j] == 1 and row_sum[i] == 1 and cols_sum[j] == 1:
                    ans += 1
        return ans