class Solution(object):
    def runningSum(self, nums):
        ans = []
        n = len(nums)
        total = 0
        for i in range(n):
            total += nums[i]
            ans.append(total)
        return ans