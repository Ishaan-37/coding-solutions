class Solution(object):
    def nextGreaterElements(self, nums):
        n = len(nums)
        ans = []
        for i in range(n):
            found = -1
            for j in range(i+1, i+n):
                if nums[i] < nums[j % n]:
                    found = nums[j % n]
                    break
            ans.append(found)
        return ans