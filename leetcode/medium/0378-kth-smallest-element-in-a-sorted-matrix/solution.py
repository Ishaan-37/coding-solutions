class Solution(object):
    def kthSmallest(self, matrix, k):
        arr = sum(matrix , [])
        arr.sort()
        return arr[k-1]
            