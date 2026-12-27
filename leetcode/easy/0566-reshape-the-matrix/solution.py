class Solution(object):
    def matrixReshape(self, mat, r, c):
        flat = [num for row in mat for num in row]
        if len(flat) != r*c :
            return mat
        ans = []
        for i in range(0 , len(flat) , c):
            ans.append(flat[i: i+c])
        return ans