class Solution(object):
    def minimumSumSubarray(self, nums, l, r):
        n = len(nums)
        ans = float('inf')
        for i in range(n):
            for j in range(l , r+1):
                if i+j <= n:
                    s = sum(nums[i : i+j])
                    if s> 0:
                        ans = min(ans, s)
        if ans == float('inf'):
            return -1
        return ans