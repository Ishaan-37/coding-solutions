class Solution(object):
    def numSubarrayProductLessThanK(self, nums, k):
        n = len(nums)
        count = 0
        for i in range(n):
            product = 1
            for j in range(i, n):
                product *= nums[j]
                if product < k:
                    count += 1
        return count