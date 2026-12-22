class Solution(object):
    def alternatingSubarray(self, nums):
        left = 0
        ans = -1       
        for right in range(1, len(nums)):
            # 1. Check karo kya current window alternating continue kar rahi hai
            if right - left == 1:
                if nums[right] - nums[right - 1] == 1:
                    ans = max(ans, 2)
                else:
                    left = right
            elif nums[right] == nums[right - 2]:
                # Pattern match hua -> window expand rehne do
                ans = max(ans, right - left + 1)
            else:
                # Pattern toot gaya -> left ko reset karo
                if nums[right] - nums[right - 1] == 1:
                    left = right - 1
                    ans = max(ans, 2)
                else:
                    left = right  
        return ans