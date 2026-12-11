class Solution(object):
    def findClosestElements(self, arr, k, x):
        return sorted(sorted(arr, key=lambda a: abs(a - x))[:k])