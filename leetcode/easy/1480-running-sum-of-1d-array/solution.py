class Solution(object):
    def runningSum(self, nums):
        '''def solve(i):
            if i == 0:
                return
            solve(i - 1)
            nums [i] = nums[i] + nums[i -1]
        solve(len(nums) - 1)
        return nums'''
        ans = []
        sum = 0 
        for i in range(len(nums)):
            ans.append(nums[i] + sum)
            sum += nums[i]
        return ans