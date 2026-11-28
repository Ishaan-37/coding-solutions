class Solution(object):
    def matrixReshape(self, mat, r, c):
        m = len(mat)
        n = len(mat[0])
        arr = sum(mat, [])
        if len(arr) != r * c:
            return mat
        ans = []
        for i in range(0, len(arr) , c):
            row = arr[i:i+c]
            ans.append(row)

        return ans