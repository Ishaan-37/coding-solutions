class Solution(object):
    def hammingWeight(self, n):
        from collections import Counter
        return bin(n).count('1')
