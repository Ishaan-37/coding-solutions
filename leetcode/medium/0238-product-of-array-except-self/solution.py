
'''
class Solution(object):
    def productExceptSelf(self, nums):
        ans = []
        from itertools import combinations
        from functools import reduce
        from operator import mul
        for c in combinations(nums, len(nums)-1):
            prod = reduce(mul, c, 1)
            ans.append(prod)
        return ans[:: -1]
        '''
class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        ans = [1] * n
        prefix = 1
        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(n-1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]
        return ans