class Solution(object):
    def containsDuplicate(self, nums):
        from collections import Counter 
        ans = Counter(nums)
        for i in ans:
            if ans[i] > 1:
                return True
        return False