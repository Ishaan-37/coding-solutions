class Solution(object):
    def sortColors(self, nums):
        zeros = nums.count(0)
        ones = nums.count(1)
        twos = nums.count(2)
        for i in range(len(nums)):
            if i < zeros:
                nums[i] = 0
            elif i < zeros + ones:
                nums[i] = 1
            else:
                nums[i] = 2