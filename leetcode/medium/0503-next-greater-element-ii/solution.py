class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n=len(nums)
        nums=nums+nums
        ans = [-1]*n

        for i in range(n):
            for j in range (i+1,2*n):
                if nums[j]>nums[i]:
                    ans[i]=nums[j]
                    break
        return ans