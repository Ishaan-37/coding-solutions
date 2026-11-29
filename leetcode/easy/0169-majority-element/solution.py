class Solution(object):
    def majorityElement(self, nums):
        n = len(nums)
        from collections import Counter
        count = Counter(nums)
        return max(count, key=count.get)