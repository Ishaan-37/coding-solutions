class Solution(object):
    def findRotation(self, mat, target):
        for _ in range(4):
            if mat == target:
                return True
            # Rotate 90 degrees clockwise (Reverse + Transpose)
            mat.reverse()
            for i in range(len(mat)):
                for j in range(i):
                    mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
        return False