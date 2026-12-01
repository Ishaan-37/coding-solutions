class Solution(object):
    def generate(self, numRows):
        ans = []
        for i in range(numRows):            
            val = 1
            row = [1]
            for j in range(i):
                val = val *(i-j) // (j+1)
                row.append(val)
            ans.append(row)
        return ans