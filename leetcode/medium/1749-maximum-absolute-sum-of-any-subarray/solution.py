class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        from itertools import accumulate
        prefix = [0] + list(accumulate(nums))
        return max(prefix) - min(prefix)