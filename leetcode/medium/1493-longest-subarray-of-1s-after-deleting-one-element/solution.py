class Solution(object):
    def longestSubarray(self, nums):
        left = 0
        ans = 0
        zeros = 0
        for right in range(len(nums)):
            if nums[right] == 0:        # 1. EXPAND: agar naya element 0 hai toh count badhao
                zeros += 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            ans = max(ans , right - left)
        return ans