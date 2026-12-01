class Solution(object):
    def plusOne(self, digits):
        ans = int(''.join(map(str, digits)))
        arr = ans + 1
        return list(map(int,str(arr)))