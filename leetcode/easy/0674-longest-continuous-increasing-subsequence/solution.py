class Solution(object):
    def findLengthOfLCIS(self, nums):
        left = 0
        ans = 1
        for right in range(1 ,len(nums)):
            if nums[right] <= nums[right-1]:
                left = right
            ans = max(ans, right - left +1)
        return ans