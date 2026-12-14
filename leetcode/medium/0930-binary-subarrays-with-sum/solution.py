class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        def atMost(k):
            if k<0:
                return 0
            left = 0
            window_sum = 0
            ans = 0
            for right in range(len(nums)):
                window_sum += nums[right]
                while window_sum > k:
                    window_sum -= nums[left]
                    left += 1
                ans += right - left+1
            return ans
        return atMost(goal) - atMost(goal-1)