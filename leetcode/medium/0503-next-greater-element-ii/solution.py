class Solution(object):
    def nextGreaterElements(self, nums):
        n = len(nums)
        ans = [-1] * n
        stack = []
        for i in range(2 * n):
            pos = i % n
            while stack and nums[pos] > nums[stack[-1]]:
                old = stack.pop()
                ans[old] = nums[pos]
            if i < n:
                stack.append(pos)
        return ans