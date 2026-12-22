class Solution(object):
    def longestAlternatingSubarray(self, nums, threshold):
        n = len(nums)
        ans = 0       
        for l in range(n):
            if nums[l] % 2 == 0 and nums[l] <= threshold:# Step 1: Check karo kya yahan se valid subarray start ho sakta hai?
                curr_len = 1               
                for r in range(l + 1, n):# Step 2: Ab aage 'r' ko badhate jao jab tak rules match karein
                    if nums[r] <= threshold and nums[r] % 2 != nums[r - 1] % 2:
                        curr_len += 1
                    else:
                        break                       
                ans = max(ans, curr_len) # Step 3: Max length save karo
        return ans